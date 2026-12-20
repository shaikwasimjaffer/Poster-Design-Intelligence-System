# Category Pack C10 — Gaming

- **File:** `categories/gaming.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL gaming and interactive entertainment visuals (esports tournaments, LAN events, indie game showcases, RPG nights, streams, arcades, cosplay meetups, game jams). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `game jam`, `esports tournament`, `lan party`, `indie showcase`, `watch party`, `cosplay contest`, `board game night`, `arcade night`, `grand finals`
- **Core keywords (+2):** `gaming`, `esports`, `game`, `console`, `lan`, `rpg`, `stream`, `arcade`, `cosplay`, `tabletop`, `bracket`, `speedrun`, `streamer`, `quest`, `pixel`
- **Aliases (+1):** `roster`, `matchup`, `guild`, `controller`, `lobby`, `playtest`, `mod`, `retro`, `multiplayer`
- **Anti-triggers (-3):** If `football`, `cricket`, `marathon`, `stadium` (physical athletics) dominate -> defer to `C01` (`sports.md`). If `hackathon`, `software`, `api`, `devops` dominate -> defer to `C06` (`technology.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **Esports / Competitive Bracket:** `VS-03`/`VS-05`, crisp geometric split (`COMP-7`/`COMP-3`), upright condensed grotesque (`TYPE-3`/`TYPE-6`), `CHR-02`/`CHR-05`/`CHR-06`/`CHR-09`.
- **Indie Game Showcase / Game Jam:** `VS-02`/`VS-10`, tactile print/Risograph or restrained grid, crisp geometric motif, `CHR-01`/`CHR-08`/`CHR-11`/`CHR-12`.
- **Tabletop / RPG / Board Game Night:** `VS-07`/`VS-04`/`VS-08`, warm tactile paper/wood/ink craft, `CHR-01`/`CHR-03`/`CHR-04`/`CHR-07`.
- **Retro Arcade / Community LAN:** `VS-05`/`VS-02`, disciplined halftone or restrained pixel motif (not rainbow overload), `CHR-05`/`CHR-09`/`CHR-12`.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
- **Identity anchors:** game/team/event logo, character/key-art silhouette, player/cosplayer portrait, verified bracket/matchup graphics.
- **Factual anchors:** event/game title, teams/players, date/time + timezone (if online), venue/platform name, verified rules/format/prize pool.
- **Usually flexible:** noisy purple-cyan lightning borders, fake glowing controller icons, chaotic smoke/spark overlays hiding schedule text.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Exact game title / tournament name + format (`1v1`, `5v5`, `Swiss`, `Open`).
- Date, start time, and **timezone** (crucial for online events — omit if unknown!).
- Venue OR verified stream/lobby platform (never invent URLs, Twitch handles, Discord invites, or prize money!).
- Entry/registration/check-in deadline.

## 5. Anti-Cliché & Craft Guardrails
- Ban generic neon purple-cyan explosion fog, slanted italic "gamer" fonts, `///` diagonal hazard stripes, random floating controllers/headsets, and fake HUD brackets.
- Use bold editorial color blocking, sharp figure-ground separation, upright heavy display type, and clean tabular schedule cells (`HIER-4`).
- Never generate unauthorized copyrighted game characters or league logos unless supplied or authorized.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Pick one crisp visual metaphor tied to the sub-genre (tactile dice/map for tabletop, clean Swiss bracket geometry for esports), strong contrast, zero slop.
- **Existing-image update:** Lock team/player crests, faces, and exact matchup/date copy; strip cheap neon sparks and rebuild scannable schedule contrast.
