# Category Pack C02 — Movie

- **File:** `categories/movie.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL cinema and moving-image releases (features, indie films, screenings, premieres, documentaries, short films, festivals, retrospectives). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `film festival`, `movie night`, `short film`, `outdoor screening`, `world premiere`, `director q&a`, `opening night`, `special screening`, `double feature`, `box office`
- **Core keywords (+2):** `movie`, `film`, `cinema`, `screening`, `premiere`, `documentary`, `trailer`, `director`, `biopic`, `thriller`, `horror`, `sci-fi`, `animation`, `feature`, `cast`
- **Aliases (+1):** `reel`, `runtime`, `credits`, `billing`, `matinee`, `showtime`, `ticket`, `projection`, `noir`, `indie film`, `imax`, `35mm`
- **Anti-triggers (-3):** If `stage play`, `broadway`, `monologue`, `opera` dominate -> defer to `C18` (`theatre.md`). If `concert film`, `live band`, `gig` (live music primary) dominate -> defer to `C04` (`music.md`). If `youtube`, `vlog`, `tiktok`, `thumbnail` dominate -> defer to `C42` (`social.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **Blockbuster / Theatrical / Genre Feature:** `PIPE-B` (`MED-B1`/`MED-B2`) or `VS-06`, radical scale contrast, strong focal silhouette, `POL` matched to mood (nocturnal `CHR-05`/`CHR-09` for thriller/sci-fi/noir; warm `CHR-01`/`CHR-03`/`CHR-10` for adventure/drama).
- **Indie / Art-House / Film Festival:** `VS-04`/`VS-06`/`VS-07`, `COMP-1` or `COMP-5` wide margin, `TYPE-2` editorial serif or `TYPE-1`, restrained poetic metaphor (`META-A1`/`META-B1`).
- **Documentary / Retrospective / Archival:** `VS-01`/`VS-08`, honest documentary still/frame, `TYPE-1`/`TYPE-5` crisp metadata, `CHR-01`/`CHR-03`/`CHR-06`/`CHR-09`.
- **Community / Outdoor / Student Screening:** `VS-02`/`VS-06`, `MED-A1` (2–3 ink Risograph), `COMP-4` clear showtime grid, `CHR-01`/`CHR-04`/`CHR-12`.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
Boost `M`/`C`/`S` recognition when observed (never invent if absent):
- **Identity anchors:** lead character face/expression/silhouette, defining story prop/location, exact film title wordmark/logotype, key cast pose.
- **Factual anchors:** title, tagline (if visible), director/cast credits, billing block, release date/showtime, cinema venue, verified rating/laurel badges.
- **Usually flexible:** muddy background grain, awkward empty sky/wall borders, cluttered lower frame competing with title/credits.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Exact film title + optional verified tagline.
- Cast/director credit line (only verified names, exact spelling/order).
- Screening date, showtime, and venue (or release window if theatrical poster).
- Runtime, rating, language/subtitles, or Q&A note (omit if unknown — never invent laurels, star ratings, `"Coming Soon"`, or `"In Theaters"`!).
- Uncluttered lower/upper band reserved for title or billing block.

## 5. Anti-Cliché & Craft Guardrails
- Ban generic floating-head pyramid collages, teal-and-orange explosion haze, fake festival laurels, invented MPAA/BBFC ratings, and meaningless unreadable billing-block gibberish.
- Build one unforgettable visual metaphor or singular dramatic frame—give the title room to breathe.
- Preserve exact actor likenesses, custom title lettering, and verified laurel count/wording on edits.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Lead with mood, genre lighting polarity, and one iconic visual idea; keep credits ultra-clean or reserve space for post-layout typesetting.
- **Existing-image update:** Protect lead likeness, key prop, and title lockup verbatim; elevate cinematic framing, contrast, lighting cohesion, and credits legibility.
