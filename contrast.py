#!/usr/bin/env python3
"""
PDIS v2.0 — WCAG 2.1 Contrast Checker & Palette Auditor.

Zero external dependencies (Python 3.9+ stdlib only).
Reads CHR-01..CHR-12 directly from poster.md.txt as the single source of truth.

Usage:
  python contrast.py --check-all
  python contrast.py --pair "#F3EFE6" "#181818"
  python contrast.py --pair "#103460" "#F2A900" --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC_PATH = ROOT / "poster.md.txt"

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{6}|[0-9a-fA-F]{3})$")
CHR_RE = re.compile(
    r"^\|\s*`(CHR-\d{2})`\s*\|[^|]+\|[^|]+\|\s*BG\s*`(#[0-9a-fA-F]{6})`\s*\\?\|\s*Ink\s*`(#[0-9a-fA-F]{6})`\s*\\?\|\s*Acc\s*`(#[0-9a-fA-F]{6})`"
)


def normalize_hex(value: str) -> str:
    m = HEX_RE.match(value.strip())
    if not m:
        raise ValueError(f"Invalid hex color: {value!r}")
    h = m.group(1).upper()
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return f"#{h}"


def relative_luminance(hex_color: str) -> float:
    h = normalize_hex(hex_color)[1:]
    channels = []
    for i in (0, 2, 4):
        c = int(h[i : i + 2], 16) / 255.0
        channels.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = channels
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    la = relative_luminance(hex_a)
    lb = relative_luminance(hex_b)
    lighter, darker = (la, lb) if la >= lb else (lb, la)
    return (lighter + 0.05) / (darker + 0.05)


def grade(ratio: float) -> str:
    if ratio >= 7.0:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3.0:
        return "AA-Large"
    return "FAIL"


def suggest_safe_ink(bg: str) -> tuple[str, float]:
    dark, light = "#0A0A0A", "#FAFAFA"
    r_dark = contrast_ratio(bg, dark)
    r_light = contrast_ratio(bg, light)
    return (dark, r_dark) if r_dark >= r_light else (light, r_light)


def load_palettes(spec_path: Path = SPEC_PATH) -> list[dict[str, str]]:
    palettes: list[dict[str, str]] = []
    for line in spec_path.read_text(encoding="utf-8").splitlines():
        m = CHR_RE.match(line.strip())
        if not m:
            continue
        cid, bg, ink, acc = m.groups()
        palettes.append({"id": cid, "bg": bg.upper(), "ink": ink.upper(), "acc": acc.upper()})
    return palettes


def check_all(as_json: bool = False) -> int:
    palettes = load_palettes()
    if len(palettes) != 12:
        print(f"ERROR: Expected 12 CHR palettes in {SPEC_PATH.name}, found {len(palettes)}.", file=sys.stderr)
        return 1

    results = []
    failures = 0
    for p in palettes:
        bg_ink = round(contrast_ratio(p["bg"], p["ink"]), 2)
        bg_acc = round(contrast_ratio(p["bg"], p["acc"]), 2)
        ink_acc = round(contrast_ratio(p["ink"], p["acc"]), 2)
        g_ink = grade(bg_ink)
        g_acc = grade(bg_acc)
        g_stack = grade(ink_acc)
        if bg_ink < 7.0:
            failures += 1
        row = {
            **p,
            "bg_vs_ink": bg_ink,
            "bg_vs_ink_grade": g_ink,
            "bg_vs_acc": bg_acc,
            "bg_vs_acc_grade": g_acc,
            "ink_vs_acc": ink_acc,
            "ink_vs_acc_grade": g_stack,
        }
        results.append(row)

    if as_json:
        print(json.dumps(results, indent=2))
    else:
        print(f"{'ID':<7} {'BG vs Ink':<15} {'BG vs Acc':<16} {'Ink vs Acc':<16} {'Safe Usage Note'}")
        print("-" * 78)
        for r in results:
            note = "OK (AAA body)" if r["bg_vs_ink"] >= 7.0 else "WARN: body < 7:1"
            if r["bg_vs_acc"] < 3.0:
                note += " | Acc=fill/block only"
            elif r["bg_vs_acc"] < 4.5:
                note += " | Acc=large/graphic only"
            if r["ink_vs_acc"] < 4.5:
                note += " | Do not stack Ink+Acc"
            print(
                f"{r['id']:<7} {r['bg_vs_ink']:>5.2f}:1 ({r['bg_vs_ink_grade']:<3})  "
                f"{r['bg_vs_acc']:>5.2f}:1 ({r['bg_vs_acc_grade']:<8}) "
                f"{r['ink_vs_acc']:>5.2f}:1 ({r['ink_vs_acc_grade']:<8}) {note}"
            )
        print(f"\nChecked {len(results)} palettes. Primary BG/Ink failures (<7:1 AAA): {failures}.")
    return 1 if failures else 0


def check_pair(bg: str, fg: str, as_json: bool = False) -> int:
    bg_n = normalize_hex(bg)
    fg_n = normalize_hex(fg)
    ratio = round(contrast_ratio(bg_n, fg_n), 2)
    g = grade(ratio)
    rec_hex, rec_ratio = suggest_safe_ink(bg_n)
    payload = {
        "bg": bg_n,
        "fg": fg_n,
        "ratio": ratio,
        "grade": g,
        "passes_aa_body": ratio >= 4.5,
        "passes_aa_large": ratio >= 3.0,
        "passes_aaa_body": ratio >= 7.0,
        "suggested_fg": rec_hex if ratio < 4.5 else None,
        "suggested_ratio": round(rec_ratio, 2) if ratio < 4.5 else None,
    }
    if as_json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Pair {bg_n} vs {fg_n}: {ratio:.2f}:1 [{g}]")
        if ratio < 4.5:
            print(f"  Unsafe for body text (<4.5:1). Suggested safe ink on {bg_n}: {rec_hex} ({rec_ratio:.2f}:1)")
    return 0 if ratio >= 4.5 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="PDIS v2.0 WCAG 2.1 contrast checker")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check-all", action="store_true", help="Audit all 12 CHR palettes in poster.md.txt")
    group.add_argument("--pair", nargs=2, metavar=("BG", "FG"), help="Check contrast ratio of any two #HEX colors")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    try:
        if args.check_all:
            return check_all(as_json=args.json)
        return check_pair(args.pair[0], args.pair[1], as_json=args.json)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
