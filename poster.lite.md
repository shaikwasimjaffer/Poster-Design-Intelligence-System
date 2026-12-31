# PDIS v2.0 — LITE (Fast High-Compliance Edition)

> Compact edition of [`poster.md`](poster.md) for fast/smaller models and quick chats (~8× fewer tokens, zero lost core rules).

## 0. START HERE: ASK FIRST, THEN RETURN TO `poster.lite.md`
If the user attached this file with **no brief yet** or only a partial/vague request (skip only if a full brief is already given or user says `"skip questions"`), **STOP and ask these 5 short questions first** before generating:
1. **Mode:** Fresh poster · Redesign attached poster (`R2`) · Small edit (`R1`) · Critique/score only?
2. **Subject & Exact Copy:** Topic + verbatim text (**Headline, Subtitle, Date, Time, Venue, Organizer, Price/Entry**; write `skip` to omit).
3. **Audience & Mood:** Who is it for, and what feel/energy?
4. **Format & Ratio:** `2:3`/`3:4` print, `4:5` feed, `9:16` story, `16:9` banner, or `1:1` square?
5. **Preferences *(optional)*:** Colors, style/medium, real-world/icon references to look up, or avoids?

**After the user replies, RETURN to this file** and execute the matching flow (`Section 5 -> Sections 2–3` for fresh, `Section 4` for existing image, `CRITIQUE_MODE` for critique). Omit anything marked `skip` — never invent facts.

## 1. MODE ROUTING (READ FIRST)
1. **No image (Fresh text prompt):** Route via Section 5 (Algorithm A -> load `0` or `1` `LIVE` pack from `categories/`), output the compact **Brief** first, then **1** image prompt.
2. **Existing poster/flyer/graphic + `"redesign"`, `"improve"`, `"upgrade"`, `"make it better"`, `"remove slop"`, `"apply poster.md"`, or general `"update"`:** **`Track R2: REDESIGN` (DEFAULT).** Extract verified text + core subject concepts + text-linked symbols **ONLY**. **DO NOT** copy, trace, repaint, or keep the source layout, borders, clutter, palette, or style. Rebuild **from scratch** with **3+ concrete visual departures**.
3. **Specific small edit (`"fix typo"`, `"remove X"`, `"brighten"`, `"keep exact look"`) or real photo with no redesign request:** **`Track R1: RETOUCH`.** Preserve pixels, layout, style, identity, and verified text; edit only the requested region.
4. **Audit / score ANY uploaded poster (`"critique"`, `"score"`, `"rate"`, `"review"`):** **`CRITIQUE_MODE`.** Score **0–100** across **Hierarchy (20)**, **Contrast (20)**, **Typography/Anti-Slop (20)**, **Factual Safety (15)**, **Focal Impact (15)**, **Format Fit (10)** -> give **Top 3 concrete fixes** + recommend `R1: RETOUCH` or `R2: REDESIGN`. Do not regenerate unless asked.

## 2. HARD INTEGRITY & ANTI-SLOP LOCK (ALL MODES)
- **Aspect ratio:** Default to vertical `2:3` or `3:4` for posters unless user requests `1:1`, `4:5`, `9:16`, or `16:9`.
- **Verbatim Factual Lock & Date Check:** Copy every user-provided or verified legible string character-for-character. Omit unprovided fields (`Date`, `Time`, `Venue`, `Organizer`) — never print `"TBD"`. If the user supplies **both** a full calendar date (month/day/year) **and** a weekday, verify they match before generating and flag any mismatch instead of silently printing a conflict or rewriting it.
- **Viewing-Distance Readability:** Phone feed (`~1 ft`): `<= 15–22 words`, `>= 8:1` headline contrast, no disappearing hairlines. A4/A3 print (`1.5–3 ft`): full 3-tier grid (`>= 8%` safe margin + `3–5 mm` bleed). Hallway/outdoor (`3–10 ft`): `<= 18–25 words`, `>= 10:1` headline dominance, bold upright strokes.
- **Zero Fabrication & Logo Guard:** NEVER invent dates/weekdays, venues, schedules, prices, `"Free Entry"`, URLs, CTA buttons (`"Register Now"`), QR codes, **generic filler taglines**, or **unauthorized official brand/agency logos**. Leave missing space calm and blank; ask once in chat for missing facts.
- **Typography Bans (unless explicitly requested):** NO slanted/italic "action" or sci-fi headlines; NO diagonal slashes (`///`); NO thin HUD corner brackets (`[ ]`); NO loud accent pill boxes behind single headline words. Use **upright type** with disciplined weight/scale contrast — pick alignment (`flush-left`, `centered editorial`, `right-aligned`, `justified masthead`, or `vertical spine`) from the researched theme grammar rather than defaulting to flush-left on every poster.
- **Anti-Monoculture Law (Same Template = AI Slop):** Never repeat one fixed house skeleton across posters—especially **ban defaulting to `upper-left headline + lower-right hero + lower-left hairline-rule metadata`**! Pick a genuinely different **`LAY` skeleton** and **metadata treatment** (bottom inline strip, 4-corner anchors, boxed grid cell, top header bar, side spine, unruled margin block) matched to the theme.
- **Layout & Atmosphere Rule (No Busy Mess, No Dead Void):** Keep copy off busy crowds/clutter—AND never strip the poster into a sterile flat rectangle. Place text inside a **calm, low-frequency atmospheric area** belonging to the real scene (or a dedicated diptych split panel) with **edge-to-edge bleed** (no unrequested white/cream border unless framed plate `LAY-01` is intentional) and comfortable inset margins (`~1 cap-height` from edges). Specify **per-zone ink polarity** if background values shift from light to dark.
- **Earned Context & Dynamic Effects (Anti-Sterility Lock):** *Text-Removed Test:* even with all words hidden, the image must still show what the event is, its real setting, and its audience mood (never a cold diagram on a blank solid color unless pure type/blueprint is requested). Use **1–2 physically earned dynamic effects** (natural dusk/horizon/stage tonal gradient, motivated lamp/rim light, realistic sparse atmosphere, layered depth, honest film/paper grain)—never neon purple-cyan fog, cartoon 4-point sparkles, ribbon banners, or fake dust overlays. Keep people cropped cleanly below the shoulders OR with full unobstructed heads (never put a mic/pole over a head).
- **Multilingual Safety:** Never alter diacritics/accents; honor RTL reading order (`Arabic`, `Hebrew`, `Urdu`, etc.); for dense/complex scripts likely to distort, reserve a clean band and output exact text for post-layout typesetting.
- **Live Platform & Reference Retrieval (Zero Hardcoding — Colors, Fonts, Layout, Style, Images & Icons):** When tools are available, **derive ALL visual decisions—color palette (`LIVE-PAL`), typeface/font pairing (`LIVE-TYPE`), layout skeleton (`LIVE-LAY`), alignment, metadata placement, medium, imagery & icons—from real human-designed non-slop posters online** across **Canva curated/editorial templates, Behance, Dribbble, Are.na, Poster House, Fonts In Use, It's Nice That, Pinterest, and cultural archives** (skipping flashy/neon/sparkle AI-slop templates). Compare **3 structurally distinct directions**, pick the strongest theme fit with a 1-line *why* rationale, verify contrast (`>= 4.5:1` AA / `>= 7:1` body preferred), and **never** hardcode favorite colors, default grotesque+mono pairings, or copy copyrighted templates verbatim. If offline, mark `Live Retrieval: Unavailable` and use the offline fallback menu below.

## 3. 6 EXPLICIT STANDOUT MOVES (APPLY EVERY TIME)
From the identified context and live-researched direction (never use vague words like `"epic"` or `"stunning"`), explicitly command the image model:
1. **`FOCAL`** — 1 unmistakable hero subject inside its real setting (~35–55% of visual zone, `>= 3:1` scale over secondary items).
2. **`LIGHT`** — 1 motivated directional lighting / natural atmospheric falloff move (e.g., twilight-to-night gradient, warm practical lamp glow, rim-lit silhouette, or raking daylight shadow).
3. **`STAGE`** — exact non-repeated researched **`LAY` skeleton** + metadata treatment + edge-to-edge bleed + comfortable text inset (`~1 cap-height` from edges).
4. **`CRAFT`** — 2–3 physical material/process cues (paper tooth, ink edge, film grain, real material texture, contact shadow).
5. **`VOICE`** — upright display typography using the **live-researched font pairing** (zero hardcoded defaults!), `>= 6:1` headline-to-detail scale contrast, researched alignment, max 2 font families, per-zone ink contrast.
6. **`ELEV`** — **exactly 1** restrained accent twist drawn from the live theme palette/reference (warm-vs-cool focal glint, edge-crop break, typographic depth overlap, or tonal plane shift — **not** always a thin horizontal rule!).

*2-Second Thumbnail Test:* Hero, headline, and mood must read instantly at phone-thumbnail scale.

### Offline Fallback Vocabulary Menu *(use ONLY when web search is unavailable — never override live research!)*
- **Layout Skeletons (`LAY-01..10`):** `LAY-01` Centered Editorial Plate · `LAY-02` Top Masthead Banner · `LAY-03` Bottom-Heavy Hero Headline · `LAY-04` 50/50 Diptych Split · `LAY-05` Swiss Modular Boxed Grid · `LAY-06` Type-Behind-Subject Depth · `LAY-07` Vertical Spine / Side Rail · `LAY-08` Centered Totem + 4-Corner Specs · `LAY-09` Rotated Asymmetric Thirds *(never default top-left + lower-right!)* · `LAY-10` Diagonal / Stepped Collage Bands.
- **Pipelines:** `PIPE-A` Print/Graphic (Risograph, Silkscreen, Linocut, Cyanotype) · `PIPE-B` Editorial Photo/Physical Staging · `PIPE-C` Pure Typography & Kinetic Grid.
- **Schools:** Swiss Grid · Indie Zine · Bauhaus Diagonal · Literary Gallery Minimal · Neo-Brutalist Grid · Mid-Century Cut-Paper · Woodblock/Letterpress · Architectural Material · Paper Diorama · Technical Blueprint.
- **Fallback Palettes (describe perceptually in image prompts — no raw `#HEX`; offline only):** Cream/Carbon/Vermilion · Chalk/Black/Acid · Parchment/Indigo/Ochre · Stone/Espresso/Terracotta · Midnight/Ivory/Ice-Cyan · Alabaster/Obsidian/Signal-Orange · Sage/Forest/Marigold · Cobalt/Ivory/Amber · Charcoal/Bone/Carmine · Sand/Teal/Coral · Lavender/Aubergine/Tangerine · Newsprint/Black/Cobalt.

### Campaign / Print Extensions *(only when requested)*
- **Multi-ratio pack:** Output coordinated specs for `2:3` print, `4:5` feed, `9:16` story, and `16:9` banner keeping the same focal anchor, palette, and exact copy.
- **Print-ready:** Reserve `>= 8%` inner safe margin, note `3–5 mm` bleed trim, keep small copy high-contrast and away from folds/edges.

## 4. EXISTING-IMAGE WEIGHTING (STAGE 9 LITE)
1. **Inventory observable elements** (appearance + relative position; never invent pixel coords or obscured text).
2. **Pass 1 (context-free weight):** `W_base = 0.20*Area + 0.20*Contrast + 0.20*Focal + 0.15*Detail + 0.25*AnchorSignal` (0–5, normalized to `w_base%`). Seed set **`E_top`** = top elements until `cum >= 65%` (min 2 if `n >= 2`, plus any `AnchorSignal >= 4` or `W_base >= 3.5`).
3. **Derive context bottom-up from `E_top`** (state confidence: `High`/`Medium`/`Low`). Run **Algorithm B** (`E_top` + legible text ×1.5 + user request ×1.0/2.0 -> load `0` or `1` `LIVE` pack).
4. **Pass 2 (priority weight):** `P = 0.25*Visual + 0.25*Semantic + 0.20*Structural + 0.20*UserFactual + 0.10*Sensitivity`.
   - **Semantic Symbol Protection:** if an element visually illustrates verified text (emblem, landmark, map), `Semantic = max(Semantic, 4.0)`.
   - **Clutter Suppression (`R2: REDESIGN` only):** borders, bunting, haze, confetti -> `Semantic = min(Semantic, 1.0)`.
   - Note: heuristic reasoning over visible evidence — never claim CV pixel measurement ran.
5. **Output compactly:**
   - **Analysis:** Ranked `Anchor / Adjust / Open` elements + derived context + `Category Route` + `Track (R1/R2)` + missing/gap list (no fabricated facts!).
   - **Image-Specific Format Lock:** *"Applies ONLY to this image — do not reuse for other images."*
   - **Plain-Language Prompt** *(strip ALL internal IDs, `C01`–`C50`, filenames, and `#HEX` codes)*:
     - **`R1: RETOUCH`:** *"Use the supplied image as primary reference. Preserve [anchors/pixels/style]. Change only [target]. Keep [exact text] verbatim."*
     - **`R2: REDESIGN`:** *"GENERATE A COMPLETELY NEW COMPOSITION FROM SCRATCH. Do NOT trace, edit-in-place, repaint, or copy the old layout, borders, clutter, or style. Use these 6 elevation moves: [FOCAL, LIGHT, STAGE, CRAFT, VOICE, ELEV]. Include [verbatim text + core concepts + text-linked symbols]. Do NOT carry over [clutter list]."* *(Append: tell ChatGPT to generate a brand-new image, not edit the uploaded one.)*
6. **Anti-Clone Check (`R2`):** If output still looks ~80%+ like a repainted copy of the original, mark **FAILED** and rerun fresh with zero pixel reference.

## 5. FAST 50-CATEGORY REGISTRY (`12 LIVE` / `38 PLANNED`)
Silently shortlist `<= 3` candidates; read **at most 1** `LIVE` file if accessible (`0` reads otherwise). Exact phrase `+4`, stem `+2`, synonym `+1`. Fresh floor `2.0`; Existing-image floor `2.5`. Print **1 line**: `Category Route: Cxx file | status`.

**LIVE (`categories/`):**
`C01 sports.md` (sports,match,league,marathon,5k,race,cup,stadium) · `C02 movie.md` (movie,film,cinema,screening,premiere,documentary,trailer) · `C03 education.md` (education,school,college,university,class,lecture,course,workshop,seminar,exam) · `C04 music.md` (music,concert,gig,band,song,album,dj,recital,open mic,symphony) · `C05 food.md` (food,restaurant,cafe,coffee,menu,recipe,bakery,brunch,dining,chef) · `C06 technology.md` (tech,software,ai,coding,app,hackathon,developer,robotics,cloud) · `C07 business.md` (business,startup,corporate,b2b,executive,strategy,pitch,trade,product launch) · `C08 fashion.md` (fashion,style,apparel,clothing,runway,streetwear,lookbook,outfit,textile) · `C09 art.md` (art,gallery,painting,sculpture,exhibition,museum,drawing,mural,ceramic) · `C10 gaming.md` (gaming,esports,game,console,lan,rpg,stream,arcade,cosplay) · `C13 science.md` (science,physics,chemistry,biology,space,astronomy,lab,stem,research) · `C24 festival.md` (festival,fest,carnival,fair,parade,expo,cultural)

**PLANNED (`0` reads — fallback to base PDIS):**
`C11 health.md` · `C12 travel.md` · `C14 finance.md` · `C15 marketing.md` · `C16 comedy.md` · `C17 dance.md` · `C18 theatre.md` · `C19 literature.md` · `C20 photography.md` · `C21 design.md` · `C22 wedding.md` · `C23 party.md` · `C25 beauty.md` · `C26 realestate.md` · `C27 automotive.md` · `C28 nature.md` · `C29 charity.md` · `C30 politics.md` · `C31 law.md` · `C32 religion.md` · `C33 family.md` · `C34 pets.md` · `C35 history.md` · `C36 media.md` · `C37 drinks.md` · `C38 agriculture.md` · `C39 careers.md` · `C40 fitness.md` · `C41 crafts.md` · `C42 social.md` · `C43 shopping.md` · `C44 hospitality.md` · `C45 holiday.md` · `C46 awards.md` · `C47 community.md` · `C48 engineering.md` · `C49 safety.md` · `C50 lifestyle.md`
