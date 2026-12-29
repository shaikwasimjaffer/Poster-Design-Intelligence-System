#!/usr/bin/env python3
"""
PDIS v2.0 Stage 10 — Fast Local Category Router & Registry Validator.

Zero external dependencies (Python 3.9+ stdlib only).
Reads the C01–C50 table directly from poster.md so there is ONE source of truth.

Usage:
  python router.py --fresh "acoustic open mic night at the campus cafe"
  python router.py --image --elements "runner:42,finish arch:24" --text "City 5K" --request "redesign this poster"
  python router.py --validate
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC_PATH = ROOT / "poster.md"
LITE_PATH = ROOT / "poster.lite.md"
CATEGORIES_DIR = ROOT / "categories"

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in",
    "into", "is", "it", "make", "me", "my", "of", "on", "or", "poster",
    "print", "create", "design", "flyer", "banner", "graphic", "image",
    "that", "the", "this", "to", "update", "use", "using", "with",
}

ROW_RE = re.compile(
    r"^\|\s*`(C\d{2})`\s*\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|\s*`(LIVE|PLANNED)`\s*\|$"
)


@dataclass(frozen=True)
class CategoryRow:
    cid: str
    filename: str
    keywords: tuple[str, ...]
    status: str

    @property
    def path(self) -> Path:
        return CATEGORIES_DIR / self.filename


def load_registry(spec_path: Path = SPEC_PATH) -> list[CategoryRow]:
    rows: list[CategoryRow] = []
    for line in spec_path.read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line.strip())
        if not m:
            continue
        cid, filename, raw_kw, status = m.groups()
        kws = tuple(k.strip().lower() for k in raw_kw.split(",") if k.strip())
        rows.append(CategoryRow(cid=cid, filename=filename, keywords=kws, status=status))
    return rows


def tokenize(text: str) -> tuple[set[str], set[str]]:
    raw_words = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)?", text.lower())
    tokens = {w for w in raw_words if w not in STOPWORDS}
    phrases: set[str] = set()
    for n in (2, 3, 4):
        for i in range(len(raw_words) - n + 1):
            phrases.add(" ".join(raw_words[i : i + n]))
    return tokens, phrases


def score_terms(tokens: set[str], phrases: set[str], keywords: tuple[str, ...]) -> int:
    score = 0
    for kw in keywords:
        if " " in kw:
            if kw in phrases or kw.replace(" ", "-") in tokens:
                score += 4
        else:
            if kw in tokens or ("-" in kw and kw.replace("-", " ") in phrases):
                score += 2
            elif len(kw) >= 4 and any(t.startswith(kw) and len(t) <= len(kw) + 3 for t in tokens):
                score += 1
    return score


def parse_anti_triggers(pack_path: Path) -> list[tuple[tuple[str, ...], str]]:
    """Extract (trigger_terms, target_cid) rules from a LIVE pack's Anti-triggers line."""
    rules: list[tuple[tuple[str, ...], str]] = []
    for line in pack_path.read_text(encoding="utf-8").splitlines():
        if "Anti-triggers" not in line:
            continue
        for clause in line.split("If "):
            if "->" not in clause:
                continue
            cond_part, target_part = clause.split("->", 1)
            terms = tuple(t.strip().lower() for t in re.findall(r"`([^`]+)`", cond_part) if t.strip())
            target_match = re.search(r"`(C\d{2})`", target_part)
            if terms and target_match:
                rules.append((terms, target_match.group(1)))
    return rules


def apply_anti_trigger_deferral(
    candidates: list[tuple[CategoryRow, float]],
    bag: list[tuple[set[str], set[str], float]],
    registry: list[CategoryRow],
    floor: float,
) -> list[tuple[CategoryRow, float]]:
    """Lazy-check at most 1 LIVE pack's anti-triggers and defer once if triggered."""
    if not candidates or candidates[0][1] < floor:
        return candidates
    winner, w_score = candidates[0]
    if winner.status != "LIVE" or not winner.path.is_file():
        return candidates

    by_cid = {row.cid: row for row in registry}
    score_map = {row.cid: s for row, s in candidates}
    for terms, target_cid in parse_anti_triggers(winner.path):
        if any(score_terms(t, ph, terms) > 0 for t, ph, _ in bag):
            target_row = by_cid.get(target_cid)
            if not target_row:
                continue
            target_score = score_map.get(target_cid)
            if target_score is None:
                target_score = sum(score_terms(t, ph, target_row.keywords) * wt for t, ph, wt in bag)
            adjusted_winner = w_score - 3.0
            if target_score >= floor and target_score > adjusted_winner:
                updated = [(r, adjusted_winner if r.cid == winner.cid else s) for r, s in candidates]
                if target_cid not in score_map:
                    updated.append((target_row, target_score))
                updated.sort(key=lambda item: (-item[1], item[0].status != "LIVE", item[0].cid))
                return updated[:3]
    return candidates


def finalize_route(
    candidates: list[tuple[CategoryRow, float]],
    floor: float,
    tie_margin: float,
) -> dict:
    if not candidates or candidates[0][1] < floor:
        return {"route": "BASE", "file": None, "status": "FALLBACK", "score": 0.0, "alt": None}

    candidates.sort(key=lambda item: (-item[1], item[0].status != "LIVE", item[0].cid))
    winner, w_score = candidates[0]
    alt = None
    if len(candidates) > 1 and (w_score - candidates[1][1]) < tie_margin:
        alt = f"{candidates[1][0].cid} {candidates[1][0].filename}"

    if winner.status == "LIVE" and winner.path.is_file():
        status = "LIVE loaded"
        file_ref = f"categories/{winner.filename}"
    elif winner.status == "LIVE":
        status = "Not Attached"
        file_ref = f"categories/{winner.filename}"
    else:
        status = "PLANNED"
        file_ref = None

    return {
        "route": f"{winner.cid} {winner.filename}",
        "file": file_ref,
        "status": status,
        "score": round(w_score, 2),
        "alt": alt,
    }


def route_fresh(prompt: str, registry: list[CategoryRow]) -> dict:
    tokens, phrases = tokenize(prompt)
    candidates: list[tuple[CategoryRow, float]] = []
    for row in registry:
        s = float(score_terms(tokens, phrases, row.keywords))
        if s > 0:
            candidates.append((row, s))
    candidates.sort(key=lambda item: (-item[1], item[0].status != "LIVE", item[0].cid))
    top = apply_anti_trigger_deferral(candidates[:3], [(tokens, phrases, 1.0)], registry, floor=2.0)
    return finalize_route(top, floor=2.0, tie_margin=2.0)


def parse_elements(raw: str) -> list[tuple[str, float]]:
    items: list[tuple[str, float]] = []
    for part in raw.split(","):
        part = part.strip()
        if not part:
            continue
        if ":" in part:
            label, wt = part.rsplit(":", 1)
            try:
                w = float(wt.strip())
            except ValueError:
                w = 30.0
            items.append((label.strip(), w))
        else:
            items.append((part, 30.0))
    return items


def route_image(
    elements: list[tuple[str, float]],
    legible_text: str,
    user_request: str,
    registry: list[CategoryRow],
    repurpose: bool = False,
) -> dict:
    bag: list[tuple[set[str], set[str], float]] = []
    for label, w_base_pct in elements:
        wt = max(0.5, min(1.5, w_base_pct / 30.0))
        t, bg = tokenize(label)
        bag.append((t, bg, wt))
    if legible_text.strip():
        t, bg = tokenize(legible_text)
        bag.append((t, bg, 1.5))
    if user_request.strip():
        t, bg = tokenize(user_request)
        bag.append((t, bg, 2.0 if repurpose else 1.0))

    candidates: list[tuple[CategoryRow, float]] = []
    for row in registry:
        total = sum(score_terms(t, bg, row.keywords) * wt for t, bg, wt in bag)
        if total > 0:
            candidates.append((row, total))
    candidates.sort(key=lambda item: (-item[1], item[0].status != "LIVE", item[0].cid))
    top = apply_anti_trigger_deferral(candidates[:3], bag, registry, floor=2.5)
    return finalize_route(top, floor=2.5, tie_margin=1.5)


def validate_registry(registry: list[CategoryRow]) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    if len(registry) != 50:
        errors.append(f"Expected 50 registry rows, found {len(registry)}.")

    expected_ids = {f"C{i:02d}" for i in range(1, 51)}
    actual_ids = {r.cid for r in registry}
    if actual_ids != expected_ids:
        errors.append(f"ID mismatch: missing={sorted(expected_ids - actual_ids)} extra={sorted(actual_ids - expected_ids)}")

    # Check LIVE files exist and no orphan .md files (except _TEMPLATE.md)
    live_files = {r.filename for r in registry if r.status == "LIVE"}
    disk_files = {p.name for p in CATEGORIES_DIR.glob("*.md") if not p.name.startswith("_")}
    for missing in sorted(live_files - disk_files):
        errors.append(f"LIVE entry missing file: categories/{missing}")
    for orphan in sorted(disk_files - live_files):
        errors.append(f"Disk file not marked LIVE in registry: categories/{orphan}")

    # Check exact keyword collisions across rows
    kw_owner: dict[str, list[str]] = {}
    for r in registry:
        for kw in r.keywords:
            kw_owner.setdefault(kw, []).append(r.cid)
    for kw, owners in sorted(kw_owner.items()):
        if len(owners) > 1:
            warnings.append(f"Keyword collision '{kw}' across {owners}")

    # Check poster.lite.md mentions every LIVE file
    if LITE_PATH.is_file():
        lite_text = LITE_PATH.read_text(encoding="utf-8")
        for r in registry:
            if r.status == "LIVE" and r.filename not in lite_text:
                errors.append(f"poster.lite.md missing LIVE pack: {r.filename}")

    live_count = sum(1 for r in registry if r.status == "LIVE")
    planned_count = len(registry) - live_count
    print(f"Registry: {len(registry)} rows ({live_count} LIVE, {planned_count} PLANNED)")
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if not errors:
        print("Validation PASSED.")
        return 0
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description="PDIS v2.0 fast category router & validator")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--fresh", help="Route a fresh text prompt (Algorithm A)")
    group.add_argument("--image", action="store_true", help="Route an existing image (Algorithm B)")
    group.add_argument("--validate", action="store_true", help="Validate registry, LIVE files, and keyword collisions")
    parser.add_argument("--elements", default="", help="Comma-separated 'label:weight_pct' pairs for --image")
    parser.add_argument("--text", default="", help="Legible verified text extracted from the image")
    parser.add_argument("--request", default="", help="User edit/redesign request for --image")
    parser.add_argument("--repurpose", action="store_true", help="Apply 2.0x multiplier when user repurposes target category")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    registry = load_registry()
    if args.validate:
        return validate_registry(registry)

    if args.fresh is not None:
        result = route_fresh(args.fresh, registry)
    else:
        result = route_image(
            elements=parse_elements(args.elements),
            legible_text=args.text,
            user_request=args.request,
            registry=registry,
            repurpose=args.repurpose,
        )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        alt_part = f" | Alt: {result['alt']}" if result["alt"] else " | Alt: None"
        print(f"Category Route: {result['route']} [{result['status']} | score={result['score']}]{alt_part}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
