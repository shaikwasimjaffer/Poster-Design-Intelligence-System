# Category Pack C04 — Music

- **File:** `categories/music.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL music projects and events (concerts, gigs, recitals, tours, DJ sets, open mics, albums, singles, vinyl releases, choirs, orchestras, music festivals). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `open mic`, `live music`, `album release`, `listening party`, `battle of the bands`, `concert series`, `acoustic night`, `dj set`, `music festival`, `cover art`
- **Core keywords (+2):** `music`, `concert`, `gig`, `band`, `song`, `album`, `single`, `ep`, `dj`, `recital`, `tour`, `symphony`, `jazz`, `rock`, `indie`, `acoustic`, `folk`, `hip-hop`, `vinyl`
- **Aliases (+1):** `lineup`, `doors`, `soundcheck`, `setlist`, `headliner`, `choir`, `orchestra`, `tracklist`, `encore`, `songwriters`
- **Anti-triggers (-3):** If `standup`, `comedy`, `improv`, `comedian` dominate -> defer to `C16` (`comedy.md`). If `ballet`, `choreography`, `salsa` (dance primary) dominate -> defer to `C17` (`dance.md`). If `rave`, `club night`, `afterparty` (nightlife venue primary, no act focus) dominate -> defer to `C23` (`party.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **Acoustic / Folk / Singer-Songwriter / Open Mic:** `PIPE-A` or `PIPE-B`, `VS-02`/`VS-06`/`VS-08`, `MED-A1` (2–3 ink Risograph) or `MED-B1`, `CHR-01`/`CHR-03`/`CHR-04`/`CHR-10`.
- **Jazz / Classical / Orchestra / Recital:** `VS-01`/`VS-04`/`VS-06`, `TYPE-2`/`TYPE-1`, `COMP-1`/`COMP-5`, `CHR-03`/`CHR-05`/`CHR-09`.
- **Rock / Punk / Indie / Underground:** `VS-02`/`VS-05`, `MED-A1`/`MED-A3`, `TYPE-3`/`TYPE-4`/`TYPE-6`, `CHR-02`/`CHR-09`/`CHR-12`.
- **Electronic / DJ / Album & Single Cover:** `POL` nocturnal or `1:1` square (if release cover), `VS-03`/`VS-05`/`VS-10`, `META-A3` (waveforms/resonance geometry), `CHR-05`/`CHR-09`.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
Boost `M`/`C`/`S` recognition when observed (never invent if absent):
- **Identity anchors:** performer faces/hands, signature instrument silhouettes, band/artist wordmark, album artwork centerpiece, headliner text, venue marquee.
- **Factual anchors:** artist/act billing order, event/release title, date, doors vs. show time, venue, verified ticket/entry string or tracklist.
- **Usually flexible:** messy stage truss clutter, exit signs, harsh flash glare, unused corner space suitable for dates/billing.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Exact artist/act billing order (who headlines?) or release title (`Artist — Title`).
- Separate `Doors` vs. `Show` time (if live event; omit if album cover).
- Venue + city/room (only if supplied or legible).
- Entry/age/ticket wording (`Free`, price, `21+`, `RSVP` — never invent!).
- Readable grouping when lineup exceeds 5 acts (`COMP-4` structured rows).

## 5. Anti-Cliché & Craft Guardrails
- Replace glowing neon microphones, floating treble clefs, laser silhouettes, and stock crowd hands with cropped physical craft, acoustic geometry (`META-A1`/`META-A3`), or honest documentary light.
- Preserve exact artist spellings, billing hierarchy, and tracklist titles; never drop or re-order a named act.
- For `1:1` release covers, avoid cluttering with unrequested event metadata (`Date`/`Venue`) or fake streaming badges / Parental Advisory stickers.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Match genre energy (`quiet recital` != `basement punk show` != `square album cover`), anchor one musical visual metaphor, lock exact billing/title text.
- **Existing-image update:** Preserve performer likeness, instrument geometry, and exact artist/lineup text; fix stage clutter, uneven lighting, and date/venue legibility first.
