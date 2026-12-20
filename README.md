# Poster Design Intelligence System (PDIS v2.0)

A structured prompt specification (`poster.md.txt`) that turns plain event details into a clean, print-ready poster design brief and image prompt—without generic AI clutter or made-up text.

---

## Why This Exists (The Problem)

If you ask an AI image tool to *"make a poster for my open mic night"*, you usually run into the same problems:

- **Generic visuals:** Overused glowing gradients, stock-style icons, and every poster looking the same.
- **Made-up or broken details:** Fake `"FREE ENTRY"` badges, random QR codes, misspelled titles, or invented addresses.
- **Hard-to-read layouts:** Busy backgrounds behind low-contrast text with no clear visual order.

![Comparison between unstructured AI posters and structured PDIS v2.0 posters](images/problem-vs-solution.jpg)

**PDIS v2.0 fixes this** by making the AI act like an art director first. Before drawing anything, it locks your exact event words, picks one coherent print/photo/type style, checks color contrast, and writes out a short Art Direction Brief.

---

## Simple Workflow

![Four-step PDIS v2.0 workflow diagram](images/workflow-overview.jpg)

1. **Analyze & Audit:** Reads your event type, audience, mood, and word count. Locks your exact strings (title, date, time, venue, organizer) and skips any detail you did not provide instead of guessing.
2. **Pick Style & Medium:** Pairs a design school (such as Swiss Grid, Indie Zine, Bauhaus, Letterpress, or Blueprint) with one consistent medium (Print/Graphic, Editorial Photo, or Pure Typography) and an abstract visual metaphor.
3. **Lock Grid & Color:** Chooses a balanced layout, font pairing, and one of 12 contrast-checked color palettes so text stays readable.
4. **Brief First, Then Art:** Outputs the **Art Direction Brief** first so you can review the choices and exact text before generating the poster image.

---

## How to Use It

1. Open [`poster.md.txt`](poster.md.txt) and copy its contents into your AI assistant's system prompt or chat instructions.
2. **Fresh poster:** Send your event details in plain English (for example: title, date, time, venue, and organizer). Review the **Art Direction Brief** first, then generate your poster.
3. **Updating an existing image (Stage 9):** Attach or reference your existing image along with what you want changed or improved. The spec automatically switches to **Existing-Image Update Mode**—it ranks the image's visible elements using a two-pass weighting algorithm, derives the context from the highest-weight elements (without hardcoding it), maps back into PDIS Stages 1–8 to spot gaps or missed elements, locks a format **only for that image**, and outputs a plain-language handoff prompt ready to paste into ChatGPT or any other AI platform.

> **Tip:** If you leave out key details like the event type, venue, or date in a fresh poster request, the system automatically falls back to a clean Swiss typographic layout and asks you for the missing info instead of filling the poster with fake text.

---

## Smart Category Packs (5 Live of 50 Planned — Stage 10)

Instead of making the AI read 50 files every time, [`poster.md.txt`](poster.md.txt) stores a compact index of all **50 famous category filenames** and uses **two fast routing algorithms** that load **at most 1 matching file**:

- **Algorithm A (Fresh Text Prompt):** Matches keywords/phrases from your prompt against the 50-row index, silently shortlists at most 3, and lazily loads only the single winning `.md` pack (or falls back instantly to base PDIS with 0 file reads).
- **Algorithm B (Existing Image):** Reuses Stage 9's highest-weight visual elements (`E_top`), legible image text, and your edit request to route through the same 50-row index—no second image scan needed.

**Live packs currently built (broad single-word categories in `categories/`; deep personalization lives inside `poster.md.txt` and each pack's Sub-Genre Personalization Matrix):**
- [`categories/sports.md`](categories/sports.md) (`C01`) — Matches, leagues, marathons, tournaments, athletics, combat & club sports
- [`categories/movie.md`](categories/movie.md) (`C02`) — Films, cinema, premieres, screenings, documentaries, shorts, festivals
- [`categories/education.md`](categories/education.md) (`C03`) — Schools, universities, lectures, courses, workshops, bootcamps, seminars
- [`categories/music.md`](categories/music.md) (`C04`) — Concerts, gigs, recitals, DJ sets, open mics, albums, singles, festivals
- [`categories/food.md`](categories/food.md) (`C05`) — Restaurants, cafes, coffee, bakeries, menus, street food, recipes, pop-ups

The other 45 categories (`C06`–`C50`) are pre-registered as `PLANNED` so you can add them one file at a time later and flip their status to `LIVE`.

---

## Files in This Repo

- [`poster.md.txt`](poster.md.txt) — Full PDIS v2.0 prompt specification (Stages 1–10: fresh design, Stage 9 existing-image adaptive weighting & format lock, and Stage 10 fast 50-category lazy router).
- [`categories/`](categories/) — Lightweight category delta packs (`5` live now, `45` planned in the Stage 10 registry).
- [`images/problem-vs-solution.jpg`](images/problem-vs-solution.jpg) — Visual comparison showing the problems PDIS solves.
- [`images/workflow-overview.jpg`](images/workflow-overview.jpg) — Overview of the 4-step workflow.
