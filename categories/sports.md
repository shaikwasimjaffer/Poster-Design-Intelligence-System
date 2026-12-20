# Category Pack C01 — Sports

- **File:** `categories/sports.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL sports (matches, leagues, races, athletics, combat, water, outdoor, campus, and amateur events). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `match day`, `half marathon`, `5k run`, `10k run`, `sports day`, `world cup`, `championship final`, `trail run`, `title fight`, `league opener`
- **Core keywords (+2):** `sports`, `sport`, `match`, `tournament`, `league`, `marathon`, `race`, `cup`, `stadium`, `cricket`, `football`, `soccer`, `basketball`, `tennis`, `boxing`, `swimming`, `cycling`, `triathlon`, `athletics`, `team`
- **Aliases (+1):** `kickoff`, `fixture`, `athlete`, `finals`, `sprint`, `podium`, `coach`, `varsity`, `innings`, `derby`, `bib`
- **Anti-triggers (-3):** If `esports`, `valorant`, `console`, `lan` dominate -> defer to `C10` (`gaming.md`). If `yoga`, `pilates`, `gym workout`, `crossfit` (non-competitive training) dominate -> defer to `C40` (`fitness.md`). If `motorsport`, `car show`, `drift`, `f1` dominate -> defer to `C27` (`automotive.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **Team Match / Derby / League:** `VS-03`/`VS-05`, `COMP-3` (15°–25° diagonal energy), `TYPE-3`/`TYPE-6` condensed display, `CHR-02`/`CHR-06`/`CHR-09`/`CHR-12`.
- **Endurance / Marathon / Trail:** `VS-01`/`VS-08`/`VS-10`, `META-A3` (route/elevation contours) or `MED-B1`, `POL` early-morning high-key, `CHR-01`/`CHR-06`/`CHR-07`/`CHR-10`.
- **Combat / Individual / Championship:** `PIPE-B` (`MED-B2` motion duotone) or `VS-06`, dramatic scale contrast, `CHR-09`/`CHR-01`.
- **Campus / Local / Grassroots Club:** `VS-02`/`VS-01`, `MED-A1` (2-ink Risograph), `COMP-4` clear schedule grid, `CHR-01`/`CHR-03`/`CHR-12`.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
Boost `M`/`C`/`S` recognition when observed (never invent if absent):
- **Identity anchors:** athlete face/form/stride, jersey number, team crest/badge, ball/equipment contact moment, field/court/track markings.
- **Factual anchors:** matchup (`A vs B`), score/date/kickoff time, race distance/division, venue/start line, verified sponsors.
- **Usually flexible:** spectator clutter, fence haze, dead turf/sky margins usable for headline placement.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Exact matchup (`A vs B`) OR race category/distance.
- Date + start/kickoff/check-in time.
- Venue, court, stadium, or start/finish line.
- Division/age group or entry/registration detail (never invent fees, prizes, or URLs).
- Balanced visual treatment for both team crests/names in head-to-head fixtures.

## 5. Anti-Cliché & Craft Guardrails
- Avoid fake lightning bolts, exploding sparks, fire streaks, and chrome bevels; use real kinetic cropping, directional light, crisp diagonal structure, or route contour lines.
- Preserve exact anatomy, equipment shape, jersey numbers, and team colors/crests—never alter identity or favor one team unintentionally.
- Keep matchup/distance and date legible at mobile-thumbnail distance.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Match sub-genre intensity (`quiet dawn marathon` != `floodlit cup final`), use one decisive focal composition, lock exact fixture text.
- **Existing-image update:** Lock athlete likeness, crest, jersey number, and exact score/fixture copy; clean distracting edges and sharpen hierarchy contrast.
