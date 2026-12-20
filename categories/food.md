# Category Pack C05 — Food

- **File:** `categories/food.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL culinary and dining visuals (restaurants, cafes, coffee, bakeries, street food, menus, pop-up dinners, food festivals, catering, recipes, culinary products). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `coffee shop`, `pop-up dinner`, `tasting menu`, `supper club`, `brunch special`, `chef table`, `street food`, `food truck`, `cooking class`, `grand tasting`
- **Core keywords (+2):** `food`, `restaurant`, `cafe`, `coffee`, `menu`, `recipe`, `bakery`, `brunch`, `dining`, `chef`, `pastry`, `bistro`, `kitchen`, `roaster`, `ramen`, `pizza`, `dessert`, `espresso`
- **Aliases (+1):** `dish`, `specials`, `dine`, `takeaway`, `catering`, `sourdough`, `matcha`, `flavor`, `platter`, `cuisine`
- **Anti-triggers (-3):** If `brewery`, `craft beer`, `wine tasting`, `cocktail`, `taproom` (beverages primary) dominate -> defer to `C37` (`drinks.md`). If `farm`, `harvest`, `crop`, `vineyard` (agriculture primary) dominate -> defer to `C38` (`agriculture.md`). If `hotel`, `resort`, `suite` (lodging primary) dominate -> defer to `C44` (`hospitality.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **Specialty Coffee / Bakery / Artisan Kitchen:** `PIPE-B` (`MED-B1` hard natural window daylight on linen/ceramic/wood) or `PIPE-A` (`MED-A1`/`MED-A3`), `VS-04`/`VS-07`/`VS-08`, `CHR-01`/`CHR-04`/`CHR-07`/`CHR-10`.
- **Fine Dining / Editorial Menu / Supper Club:** `VS-04`, `TYPE-2` (high-contrast serif + small-caps specs), `COMP-5` wide archival margin, `CHR-01`/`CHR-03`/`CHR-04`.
- **Street Food / Night Market / Pop-Up:** `VS-02`/`VS-07`, `MED-A1`/`MED-A2`, `TYPE-3`/`TYPE-4`, `CHR-01`/`CHR-10`/`CHR-12`.
- **Packaged Culinary Product / Recipe Card:** `VS-01`/`VS-08`, `COMP-1` or `COMP-4` clean ingredient/step structure, honest natural overhead or 45° light.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
Boost `M`/`C`/`S` recognition when observed (never invent if absent):
- **Identity anchors:** hero dish/drink texture, real plating/vessel shape, crust/crumb/pour detail, cafe/restaurant wordmark, specials board, packaging label.
- **Factual anchors:** dish names, exact prices/currencies, opening hours, verified dietary tags (`V`, `GF`, `Vegan`), promo/pop-up dates.
- **Usually flexible:** stray napkins/wires/clutter, harsh fluorescent cast, cramped table edges, empty wall background suitable for clean copy.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Exact dish/item name + verified description (never invent ingredients, origin claims, or allergens!).
- Price or combo terms (omit completely if not supplied).
- Service window / hours / dates.
- Venue, address, or service mode (`Dine-in`, `Takeaway`, `Reservation` — only if verified).
- Appetizing breathing room separating food focal zone from text overlay.

## 5. Anti-Cliché & Craft Guardrails
- Keep food textures honest and matte-natural (real crumbs, condensation, ceramic glaze, natural grain); avoid plastic oversaturated HDR gloss, fake floating steam plumes, and generic fork-and-knife clip-art.
- Favor warm daylight or directional side-light (`POL` warm/high-key) that preserves appetizing natural tones—avoid sickly cool blue-green casts over food unless intentionally editorial.
- Never alter ingredient identity, portion honesty, or dietary/allergen labels in an existing photo.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Hero one physical dish/material moment or clean editorial menu layout; keep uncluttered negative space for verified prices/hours.
- **Existing-image update:** Preserve actual dish geometry, plate, and menu/price text verbatim; prioritize natural warmth, edge clutter cleanup, and crisp text contrast.
