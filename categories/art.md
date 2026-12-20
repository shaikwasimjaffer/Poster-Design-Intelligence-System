# Category Pack C09 — Art

- **File:** `categories/art.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL fine arts and exhibition visuals (galleries, museums, painting, sculpture, ceramics, printmaking, installations, murals, art fairs, open studios). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `art exhibition`, `group show`, `solo show`, `opening reception`, `open studio`, `art fair`, `artist talk`, `gallery night`
- **Core keywords (+2):** `art`, `gallery`, `painting`, `sculpture`, `exhibition`, `museum`, `drawing`, `mural`, `ceramic`, `printmaking`, `installation`, `curator`, `canvas`, `fine art`, `etching`
- **Aliases (+1):** `vernissage`, `monograph`, `retrospective`, `medium`, `archive`, `lithograph`, `relief`, `biennale`
- **Anti-triggers (-3):** If `camera`, `photo walk`, `darkroom`, `shutter` dominate -> defer to `C20` (`photography.md`). If `handmade`, `diy`, `flea`, `knitting` (craft market) dominate -> defer to `C41` (`crafts.md`). If `book`, `novel`, `poetry` dominate -> defer to `C19` (`literature.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **Contemporary Gallery / Solo Show:** `VS-04` literary/gallery minimalism, `COMP-5` generous 25–35% archival margin around one central piece or cropped detail, `TYPE-2` or `TYPE-1`, `CHR-01`/`CHR-06`/`CHR-09`.
- **Printmaking / Relief / Zine Art Fair:** `VS-02`/`VS-07`, `MED-A1`/`MED-A3` visible paper tooth and ink impression, `CHR-01`/`CHR-03`/`CHR-04`/`CHR-12`.
- **Museum Retrospective / Institutional:** `VS-01`/`VS-04`, disciplined Swiss grid, upright neo-grotesque metadata, `CHR-01`/`CHR-03`/`CHR-06`.
- **Sculpture / Installation / Spatial:** `PIPE-B` (`MED-B1` raking daylight shadow across honest stone/plaster/wood/metal), calm copy zone, `CHR-04`/`CHR-06`.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
- **Identity anchors:** original artwork pixels/brushstrokes/sculpture proportions (highest edit sensitivity — **never alter or restyle the artist's actual piece!**), artist signature, gallery wordmark.
- **Factual anchors:** exhibition title, artist name(s), opening & closing dates, viewing hours, venue/room, curator note (verified verbatim).
- **Usually flexible:** uneven gallery wall tint, distracting electrical outlets/glare around framed works, cramped margin typography.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Artist name(s) + exact exhibition title (never alter capitalization or spelling).
- Exhibition date range + opening reception time (separate if both exist).
- Gallery/museum name + room/location.
- Admission status or artist-talk date (omit if unknown — never invent ticket prices or curator blurbs!).

## 5. Anti-Cliché & Craft Guardrails
- **Artwork Sanctity Rule:** Never paint over, filter, distort, or crop essential edges of a real featured artwork unless the user explicitly asks for an abstract detail crop.
- Avoid faux gilded frames, stock paintbrush splashes, dripping rainbow paint clichés, and busy decorative overlays—quiet framing signals museum authority.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Give the visual concept wide museum-grade breathing room and disciplined upright small-scale metadata.
- **Existing-image update:** Freeze the artist's work faithfully; refine surrounding negative space, wall neutrality, glare, and exhibition typography contrast.
