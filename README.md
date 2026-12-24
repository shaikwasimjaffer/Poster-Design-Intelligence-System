<div align="center">

# Poster Design Intelligence System (PDIS v2.0)

**Turn plain event prompts—or messy existing images—into art-directed posters without generic AI slop or fabricated text.**

*A declarative, model-agnostic specification for fresh poster generation, weighted existing-image redesign, and low-latency category routing.*

<p>
  <a href="poster.md"><img src="https://img.shields.io/badge/Spec-PDIS%20v2.0-181818?style=for-the-badge" alt="PDIS v2.0 Spec"></a>
  <a href="poster.lite.md"><img src="https://img.shields.io/badge/Lite-Fast%20Edition-B84A14?style=for-the-badge" alt="PDIS Lite"></a>
  <a href=".github/workflows/validate.yml"><img src="https://github.com/shaikwasimjaffer/Poster-Design-Intelligence-System/actions/workflows/validate.yml/badge.svg" alt="Validate PDIS Spec & Tools"></a>
  <a href="#category-packs-12-live--38-planned"><img src="https://img.shields.io/badge/Categories-12%20Live%20%2F%2050%20Registry-103460?style=for-the-badge" alt="12 Live of 50 Categories"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2F855A?style=for-the-badge" alt="MIT License"></a>
</p>

<p>
  <a href="#quick-start">Quick Start</a> •
  <a href="#why-pdis-v20">Comparison</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#existing-image-mode-stage-9">Existing-Image Engine</a> •
  <a href="#category-packs-12-live--38-planned">Category Packs</a> •
  <a href="#tools--evals">Router & Evals</a> •
  <a href="#guardrails--integrity">Guardrails</a> •
  <a href="#faq">FAQ</a>
</p>

</div>

---

<p align="center">
  <img src="images/problem-vs-solution.jpg" alt="Comparison between unstructured AI poster generation and structured PDIS v2.0 art direction" width="100%">
</p>

## Why PDIS v2.0?

Ask an AI model to *"make a poster for my open mic night"* and it usually defaults to the same failure modes: glowing neon gradients, fake `"FREE ENTRY"` stickers, invented QR codes, broken spelling, and unreadable contrast.

**PDIS v2.0 fixes this at the prompt-architecture level.** Drop [`poster.md`](poster.md) into any AI model and it acts like an Executive Art Director before generating a single pixel—locking every verified string, choosing one coherent physical medium, checking contrast, and handling **both** new posters and existing-image updates through a fast, modular routing system.

| Capability | Unstructured AI Prompt | PDIS v2.0 |
| :--- | :--- | :--- |
| **Visual style** | Random neon gradients, stock clichés, repetitive layouts | 10 visual schools × 3 typed rendering pipelines, rotated via entropy `SEED` |
| **Text & factual accuracy** | Hallucinates prices, addresses, QR codes, `"TBD"`, or wrong weekdays | **Verbatim Factual Lock + Date/Weekday Cross-Check** — preserves exact strings, omits missing fields, and flags conflicting dates |
| **Freshness & real-world accuracy** | Relies on stale training memory for landmarks, icons, or styles | **Live Reference Retrieval** — searches live references for images, icons & style direction (flags `Unavailable` honestly if offline) |
| **Typography & contrast** | Low-contrast text over noisy backgrounds | 6 type systems + 12 contrast-locked perceptual pigment palettes + viewing-distance readability scaling |
| **Existing-image updates** | Overwrites faces, logos, text, or applies a fresh template blindly | **Stage 9 two-pass weighting** derives context from dominant elements & locks a one-image format |
| **Cross-platform handoff** | Breaks when moved between tools or models | Plain-language Part D prompt strips internal codes & hex values for any AI platform |
| **Category specialization** | Either generic one-size-fits-all or bloated mega-prompts | **Stage 10 lazy router** scans 50 broad categories and reads **0 or 1** compact pack (`3.6–4.1 KB`) |
| **Model & platform lock-in** | Often tied to one proprietary app or plugin | Pure Markdown — works in ChatGPT, Claude, Gemini, APIs, and local LLMs |

---

## Quick Start

Zero installs, zero dependencies, zero API keys required. Pick the spec edition that fits your model:

- **[`poster.md`](poster.md)** — Full PDIS v2.0 specification (Quick Nav TOC, Start-Here Intake, Stages 1–10, `CRITIQUE_MODE`, Appendix).
- **[`poster.lite.md`](poster.lite.md)** — Fast compact edition (~8× fewer tokens, higher compliance on smaller/faster models).
- **[`PLATFORM_GUIDE.md`](PLATFORM_GUIDE.md)** — Exact tips for ChatGPT, Gemini/Imagen, Midjourney/Flux/Ideogram, and Canva/Figma overlays.

### Option 1 — Fresh Poster (under 60 seconds)

1. Upload [`poster.md`](poster.md) (or paste its contents into custom/system instructions).
2. *(Optional, recommended)* Upload the live packs from [`categories/`](categories/) — the router automatically reads **at most one** matching file.
3. Either **just send a short message** (PDIS **Start-Here Intake** stops and asks 5 compact questions first—mode, exact copy, audience/mood, ratio, and preferences—then returns to `poster.md` once you answer) **or** send your complete event details right away to skip straight to generation:

```text
Open mic night — Acoustic Fingerstyle
Title: Quiet Strings
Date: Oct 24
Time: 7:30 PM
Venue: The Corner Cafe
```

4. PDIS outputs the **Art Direction Brief** first (including live-retrieval notes/style rationale, locked verbatim copy, date/weekday check, and missing-pillar audit), followed by one image-generator-ready prompt and optional production notes.

### Option 2 — Update or Redesign an Existing Image

1. Provide [`poster.md`](poster.md) (+ optional `categories/*.md` packs).
2. Attach or reference your existing image with your goal:

```text
Update this existing flyer so the date and venue are readable and remove clutter around the edges,
but keep the musician's face, guitar, and event title unchanged.
```

3. PDIS automatically switches to **Stage 9**, chooses the right update track—**`Track R2: REDESIGN`** (default for posters/graphics: locks verified text + key concepts + text-linked symbols, bans copying the old layout/clutter/style, and rebuilds from scratch via Stages 1–8) or **`Track R1: RETOUCH`** (for localized edits or real photos: preserves pixels and style)—and returns a self-contained prompt you can paste straight into ChatGPT or any other AI image tool.

> **ChatGPT tip for full redesigns:** When running a `Track R2: REDESIGN` prompt (**Template D2**), tell ChatGPT *"generate a brand-new image, do not edit the uploaded one"* (or paste Template D2 into a fresh chat) so the image model doesn't pixel-clone the original poster.

### Option 3 — API / Agentic Low-Latency Pipelines

Pre-run **Algorithm A** (`RouteFreshCategory`) locally against the 50-row table in Stage 10, then inject **only** `poster.md` + the single matched `categories/<name>.md` file into your model call. In Existing-Image Mode, feed Stage 9's `E_top` list into **Algorithm B** (`RouteImageCategory`) before running Pass 2.

---

## Architecture

PDIS v2.0 separates **fresh design**, **existing-image adaptation**, and **category specialization** into one low-latency routing graph:

```mermaid
flowchart TD
    A["User Input"] --> B{"Existing Image Supplied?"}
    B -- "No (Fresh Design Mode)" --> C["Stage 10 · Algorithm A (max 3 silent shortlist)"]
    C --> D["Lazy Load 0 or 1 matching category pack"]
    D --> E["Stages 1–5 · Semantic, School, Grid, Diversity & Factual Audit"]
    E --> F["Stage 6 · Art Direction Brief + Prompt + Production Notes"]

    B -- "Yes (Existing-Image Mode)" --> G["Stage 9 · Pass 0–1 Element Inventory & W_base"]
    G --> H["Adaptive Seed E_top → Derived Context & Confidence"]
    H --> I["Stage 10 · Algorithm B (reuses E_top)"]
    I --> J["Lazy Load 0 or 1 matching category pack"]
    J --> K["Stage 9 · Pass 2 Priority P & Revert-Back Gap Audit"]
    K --> L["Single-Image Format Lock + Plain-Language Handoff Prompt"]
```

<p align="center">
  <img src="images/workflow-overview.jpg" alt="Four-step PDIS v2.0 fresh poster workflow: Analyze and Audit, Pick Style and Medium, Lock Grid and Color, Brief First Then Art" width="100%">
</p>

### Stage-by-Stage Map (`poster.md`)

| Section | Role |
| :--- | :--- |
| **Start Here & Quick Nav** | **5 Interactive Intake Questions** + explicit **Return-to-`poster.md` Execution Loop**, Priority Routing & Anti-Slop Lock, and clickable TOC |
| **Section 0** | Role, architectural boundaries, verbatim/coherence mandates, and automatic mode routing |
| **Stages 1–5** | Semantic & entropy analysis (`POL`, `SEED`), Visual Schools × Pipelines, Grid/Type/Color/Contrast Lock, Diversity + **Viewing-Distance Readability**, Factual + **Date/Weekday Cross-Check** & missing-pillar audit |
| **Stage 6** | Mandatory output format for **Fresh Design Mode** (Brief with `Live Retrieval` → Generation Prompt → Optional Production Notes) |
| **Stages 7–8** | Intent reading, **Live Reference Retrieval (Images, Icons & Style Selection)**, **6 standout power moves**, anti-slop & multilingual safety, **9-point self-check** |
| **Stage 9** | **Existing-Image Adaptive Context, Two-Pass Weighting & Format-Lock** (`Steps 9.0–9.6` for `R1`/`R2` + `Step 9.7: CRITIQUE_MODE`) |
| **Stage 10** | **Fast 50-Category Registry & Dual Lazy-Loading Routing Algorithms** (A: Fresh Text, B: Existing Image) |
| **Appendix** | Quick-reference table of companion scripts, guides, templates, and evals |

---

## Existing-Image Mode (Stage 9)

Rather than hardcoding what an image "should" be or slapping a fresh poster template over it, Stage 9 uses a **two-pass non-circular weighting algorithm** to discover context from the image itself:

1. **Pass 0 — Observable Inventory:** Lists distinct visible objects, people, legible text blocks, layout zones, and image conditions using appearance and relative position (never inventing pixel coordinates or obscured copy).
2. **Pass 1 — Context-Free Base Weight (`W_base`):**
   ```text
   W_base = 0.20*Area + 0.20*Contrast + 0.20*Focal + 0.15*Detail + 0.25*AnchorSignal
   ```
   Normalized to `w_base%`. High-weight elements (`cum >= 65%`, minimum 2 when `n >= 2`, plus any `AnchorSignal >= 4` or `W_base >= 3.5` so small logos/dates survive) form **`E_top`**.
3. **Bottom-Up Context & Confidence:** Infers purpose, subject, tone, and medium strictly from `E_top` and their spatial relationships (`High` / `Medium` / `Low` confidence).
4. **Stage 10 Algorithm B:** Reuses `E_top`, legible text (`×1.5`), and user request (`×1.0`, or `×2.0` if repurposing) to pick at most **1** matching category pack—with zero second image scan.
5. **Pass 2 — Context-Informed Final Priority (`P`):**
   ```text
   P = 0.25*Visual + 0.25*Semantic + 0.20*Structural + 0.20*UserFactual + 0.10*EditSensitivity
   ```
   Normalized to `w_final%`. Hard override rules ensure user-protected items and verified legible text/logos stay in `Anchor / Preserve`.
6. **Revert-Back Gap Audit & Two-Track Strategy:** Maps the image back onto Stages 1–8 (`MATCHED` / `HYBRID` / `CUSTOM` / `ABSENT`), protects meaningful symbols tied to verified text (so emblems or landmarks aren't lost during decluttering), sorts missed elements into **Required**, **Structural Gaps**, or **Optional Non-Factual Suggestions**, and selects the right track:
   - **`Track R1: RETOUCH`** (`MODE-1` to `MODE-3`): localized fix/expansion/copy tweak or real photo — preserves pixels & style (**Template D1**).
   - **`Track R2: REDESIGN`** (`MODE-4`, **default for posters/graphics**): declares **3+ visual departures** from the source image, strips clutter/slop, recomposes from scratch via Stages 1–8, and emits an anti-cloning fresh-composition prompt (**Template D2**).
7. **Single-Image Format Lock + Cross-Platform Handoff:** Emits **Parts A–D** in order. Part D strips **every** internal ID (`VS-*`, `COMP-*`, `CHR-*`, `MODE-*`, `C01`–`C50`, `E_top`, `w_final`) and raw `#HEX` code so ChatGPT, Claude, Gemini, or any editor receives pure, self-contained visual instructions scoped strictly to that one image, followed by an **Anti-Clone Check** in Step 9.6.

> **Honest Boundary:** Stage 9's weighting formula is an in-context reasoning heuristic over visible evidence—not a computer-vision pixel detector or automated segmentation tool—unless an external CV tool actually provides measurements.

---

## Category Packs (`12 Live` / `38 Planned`)

Category filenames are **intentionally broad and single-word** (`sports.md`, `movie.md`, `education.md`) so the top-level registry stays clean, durable, and low-token. Deep personalization lives inside [`poster.md`](poster.md) and each pack's **Sub-Genre Personalization Matrix**.

### Low-Latency Routing Rules

- **Never reads all 50 files:** Scans only the compact `C01`–`C50` index table in `poster.md` (or `poster.lite.md`).
- **Silent shortlist (`<= 3`):** Evaluates at most 3 candidates internally; outputs only a **1-line `Category Route:` badge**.
- **Lazy top-1 load (`0` or `1` read):** Opens a `.md` pack only when marked `LIVE` **and** accessible in the session; falls back instantaneously to base PDIS on `PLANNED`, unattached, or weak matches (`score < 2.0` fresh / `< 2.5` existing image).
- **Tiny delta payloads:** Each live pack is `3.2–4.2 KB` with zero duplicated base rules.

### Live Packs (`categories/`)

| ID | Pack | Sub-Genres Personalized Inside |
| :--- | :--- | :--- |
| `C01` | [`categories/sports.md`](categories/sports.md) | Team matches & leagues, marathons/endurance, combat/individual, campus/club sports |
| `C02` | [`categories/movie.md`](categories/movie.md) | Blockbuster/theatrical, indie/art-house/festival, documentary/archival, community screenings |
| `C03` | [`categories/education.md`](categories/education.md) | Lectures/symposiums, workshops/bootcamps, school/admissions, online courses & exam prep |
| `C04` | [`categories/music.md`](categories/music.md) | Acoustic/open mic, jazz/classical/recital, rock/punk/indie, DJ/electronic & album covers |
| `C05` | [`categories/food.md`](categories/food.md) | Coffee/bakery/artisan, fine dining/menus, street food/pop-ups, recipes & packaged food |
| `C06` | [`categories/technology.md`](categories/technology.md) | Hackathons/sprints, dev conferences/summits, software/product releases, open-source meetups |
| `C07` | [`categories/business.md`](categories/business.md) | Executive briefings, startup pitch nights, product launches, trade shows & grand openings |
| `C08` | [`categories/fashion.md`](categories/fashion.md) | Couture/atelier, streetwear drops, runway shows, sustainable/textile apparel |
| `C09` | [`categories/art.md`](categories/art.md) | Contemporary galleries, printmaking/relief fairs, museum retrospectives, sculpture/installations |
| `C10` | [`categories/gaming.md`](categories/gaming.md) | Esports brackets, indie game showcases/jams, tabletop/RPG nights, retro arcades & LANs |
| `C13` | [`categories/science.md`](categories/science.md) | Space/astronomy nights, research talks, natural history/biology, public STEM outreach |
| `C24` | [`categories/festival.md`](categories/festival.md) | State/community fairs, cultural showcases, street festivals/night markets, multi-day expos |

<details>
<summary><strong>View all 38 planned broad categories (<code>C11</code>–<code>C50</code>)</strong></summary>

`C11` `health.md` · `C12` `travel.md` · `C14` `finance.md` · `C15` `marketing.md` · `C16` `comedy.md` · `C17` `dance.md` · `C18` `theatre.md` · `C19` `literature.md` · `C20` `photography.md` · `C21` `design.md` · `C22` `wedding.md` · `C23` `party.md` · `C25` `beauty.md` · `C26` `realestate.md` · `C27` `automotive.md` · `C28` `nature.md` · `C29` `charity.md` · `C30` `politics.md` · `C31` `law.md` · `C32` `religion.md` · `C33` `family.md` · `C34` `pets.md` · `C35` `history.md` · `C36` `media.md` · `C37` `drinks.md` · `C38` `agriculture.md` · `C39` `careers.md` · `C40` `fitness.md` · `C41` `crafts.md` · `C42` `social.md` · `C43` `shopping.md` · `C44` `hospitality.md` · `C45` `holiday.md` · `C46` `awards.md` · `C47` `community.md` · `C48` `engineering.md` · `C49` `safety.md` · `C50` `lifestyle.md`

See the full trigger keyword stems in [`poster.md`](poster.md) under **Stage 10**.

</details>

---

## Tools & Evals

### Local Category Router (`router.py`)
Stdlib-only Python CLI that parses the `C01`–`C50` table directly from `poster.md` (zero duplicate config, `< 5 ms` lookup, zero LLM tokens):

```bash
# Route a fresh text prompt (Algorithm A)
python router.py --fresh "acoustic open mic night at the campus cafe"

# Route an existing image from Stage 9 E_top elements (Algorithm B)
python router.py --image --elements "runner:42,finish arch:24" --text "City 5K" --request "redesign this poster"

# Validate all 50 rows, LIVE files, poster.lite.md sync, and keyword collisions
python router.py --validate
```

### Poster Critique Mode (`CRITIQUE_MODE`)
Upload **any** poster (PDIS-made or not) and say `"critique this poster"` or `"score this"`. Returns a **0–100 scorecard** across **Hierarchy (20)**, **Contrast (20)**, **Typography/Anti-Slop (20)**, **Factual Integrity (15)**, **Focal Impact (15)**, and **Format Fit (10)** — plus the **Top 3 Concrete Fixes** and whether to run `R1: RETOUCH` or `R2: REDESIGN`.

### WCAG Contrast Checker (`contrast.py`)
Stdlib-only WCAG 2.1 luminance & contrast auditor reading `CHR-01`–`CHR-12` directly from `poster.md`:

```bash
# Audit all 12 built-in PDIS palettes (BG/Ink, BG/Accent, Ink/Accent)
python contrast.py --check-all

# Check any custom brand #HEX pair (auto-suggests a safe ink if <4.5:1)
python contrast.py --pair "#F3EFE6" "#181818"
```

### Automated CI (`.github/workflows/validate.yml`)
Runs automatically on every push and PR to `main`:
- `python router.py --validate` (50 rows, live file sync, `poster.lite.md` sync, zero keyword collisions)
- `python contrast.py --check-all` (verifies all 12 `CHR` palettes pass WCAG AAA `>= 7:1`)
- Validates `evals/cases.json` schema, enforces `categories/*.md` `<= 60` line budgets, and guards against hardcoded test-specific references.

### Regression Eval Suite (`evals/`)
[`evals/cases.json`](evals/cases.json) provides 10 neutral pass/fail test cases covering minimal prompts, dense `DENS-3` lineups, explicit aspect-ratio overrides, print-ready A3 specs, Arabic RTL + multi-ratio campaigns, `Track R2: REDESIGN`, and `Track R1: RETOUCH`. See [`evals/README.md`](evals/README.md).

---

## Design System Snapshot

<details>
<summary><strong>Explore the built-in Visual Schools, Pipelines, Layouts, Type & Color Modes</strong></summary>

- **10 Visual Schools (`VS-01`–`VS-10`):** Swiss International, Indie Zine & DIY, Bauhaus & Constructivist, Literary & Gallery Minimalism, Neo-Brutalist & Kinetic Acid, Mid-Century Modernist, Vernacular Woodblock & Letterpress, Architectural & Material Editorial, Tactile Paper-Sculpture Diorama, Technical Blueprint & Acoustic Schematic.
- **3 Typed Rendering Pipelines:** `PIPE-A` Tactile Print & Graphic Illustration · `PIPE-B` Editorial Photography & Physical Staging · `PIPE-C` Pure Typographic & Kinetic Grid.
- **7 Spatial Compositions (`COMP-1`–`COMP-7`):** Asymmetric Thirds, Monumental Typographic Takeover, Diagonal Dynamic Axis, Swiss Modular Banding, Central Totem, Full-Bleed Macro Crop, Asymmetric Split Column.
- **6 Typography Systems (`TYPE-1`–`TYPE-6`):** Neo-Grotesque + Mono, Editorial Serif + Geometric Sans, Condensed Display + Neutral Sans, Woodtype/Stamped + Grotesque, Single-Family Sans, Stretched Brutalist + Micro Mono.
- **12 Contrast-Locked Perceptual Palettes (`CHR-01`–`CHR-12`):** Hex references stay strictly in the Brief; image prompts receive perceptual pigment descriptions only.
- **4 Information Hierarchies (`HIER-1`–`HIER-4`):** Hairline Tabular Rule, Perimeter Margin Anchors, Diagonal Axis Lock, Modular Spec Grid.
- **Tier C Fallback:** Underspecified requests automatically fall back to clean Swiss typography (`PIPE-C`, `VS-01`, `COMP-1`, `TYPE-1`, `CHR-01`, `HIER-1`) with zero decorative filler and prompt for missing details.

</details>

---

## Guardrails & Integrity

- **Verbatim Factual Lock & Date/Weekday Check:** Every user-provided or verified legible string is copied character-for-character. Relative times (`"This Friday"`, `"Tomorrow"`) are never rewritten into invented dates or weekdays; when **both** a full calendar date (month/day/year) and weekday are given, PDIS verifies they match and flags any mismatch before generating.
- **Zero Fabrication & Logo Guard:** Never invents prices, `"Free Entry"` badges, dates, venues, schedules, CTA buttons (`"Register Now"`), generic filler taglines or slogans, street addresses, QR codes, URLs, festival laurels, ratings, sponsors, or unauthorized official brand/agency logos.
- **Live Reference Retrieval (Images, Icons & Style):** When search tools exist, PDIS grounds real-world subjects, venues, landmarks, products, and icons/pictograms/emblems via live web retrieval—and evaluates 2–3 live domain-authentic style references with a brief *why* rationale instead of relying blindly on training memory (without copying copyrighted/watermarked assets verbatim). Offline tools honestly flag `Live Retrieval: Unavailable`.
- **Hard Typographic & Layout Anti-Slop:** Bans slanted/italic "action" headlines, `///` diagonal slashes, thin HUD corner brackets, and accent pill boxes behind single words; enforces a calm **40–55% negative-space copy field** with upright flush-left type opposing the hero subject (never centered text stamped over a busy photo).
- **Viewing-Distance Readability:** Calibrates word density, stroke weight, and headline dominance to the target viewing distance (`~1 ft` phone feed vs. `1.5–3 ft` A4/A3 print vs. `3–10 ft` hallway/outdoor poster).
- **Missing-Pillar Audit:** Fresh event posters omit absent essentials among `Headline`, `Date`, `Time`, `Venue`, and `Organizer` instead of printing `"TBD"`, preserve calm blank space where details belong, and ask once in chat for missing facts.
- **Single-Image Isolation:** Stage 9 never carries one image's derived context, element weights, or Format Lock over to another image.
- **Campaign Multi-Ratio & Print Safety:** Stage 4 re-flows grids cleanly across `2:3`, `4:5`, `9:16` (with UI safe zones), and `16:9` banners, and enforces `>= 8%` safe margins + `3–5 mm` bleed notes for print requests.
- **Multilingual & RTL Script Safety:** Stage 8 preserves diacritics, mirrors alignment for RTL scripts (`Arabic`, `Hebrew`, `Urdu`, `Persian`), and defaults complex scripts to clean vector overlay typesetting.
- **Typography Safety:** For dense or tiny text that image decoders frequently corrupt, Stage 8 reserves a clean high-contrast area and flags exact copy for post-layout typesetting.

---

## FAQ

<details>
<summary><strong>Do I have to upload all 50 category files?</strong></summary>
<p>No. Only 12 broad packs exist today (<code>sports</code>, <code>movie</code>, <code>education</code>, <code>music</code>, <code>food</code>, <code>technology</code>, <code>business</code>, <code>fashion</code>, <code>art</code>, <code>gaming</code>, <code>science</code>, <code>festival</code>), and even once all 50 exist, Stage 10 reads <strong>at most one</strong> matching file per request. If a pack is <code>PLANNED</code> or not attached, PDIS falls back instantly with zero extra file reads.</p>
</details>

<details>
<summary><strong>Does it work without an image generator attached?</strong></summary>
<p>Yes. PDIS outputs the structured Brief (or Stage 9 weighted analysis + Format Lock) followed by one clean, copy-paste-ready prompt for any external image generator or editor.</p>
</details>

<details>
<summary><strong>Why are category files named <code>sports.md</code> and <code>movie.md</code> instead of narrow niches?</strong></summary>
<p>Broad single-word filenames keep the 50-category registry small, fast to scan, and non-overlapping. Sub-genre nuances (e.g., <em>campus 5K</em> vs. <em>floodlit league derby</em>) are handled by <code>poster.md</code> plus the Sub-Genre Personalization Matrix inside each pack.</p>
</details>

<details>
<summary><strong>Can I paste Stage 9's output into another AI that has never seen <code>poster.md</code>?</strong></summary>
<p>Yes. Stage 9 Part D translates every internal ID, score, and hex reference into plain, self-contained visual language with an explicit single-image scope rule.</p>
</details>

<details>
<summary><strong>Why did PDIS leave out my date, price, or a QR code?</strong></summary>
<p>By design. Unprovided details are omitted from the artwork and flagged in the Brief rather than guessed. Supply them in your next message to lock them in verbatim.</p>
</details>

<details>
<summary><strong>Does Stage 9 run real computer vision or saliency heatmaps?</strong></summary>
<p>No. Unless an external vision/segmentation tool provides measurements, the two-pass formula is a transparent in-context reasoning rubric over visible evidence.</p>
</details>

---

## Repository Structure

```text
Poster-Design-Intelligence-System/
├── .github/workflows/
│   └── validate.yml          # CI checks: router, WCAG contrast, evals JSON, line budgets, neutrality
├── poster.md                 # Full PDIS v2.0 spec (Intake, Quick Nav, Stages 1–10, CRITIQUE_MODE, Appendix)
├── poster.lite.md            # Compact fast edition (~8× fewer tokens)
├── router.py                 # Local Stage 10 router & registry validator (stdlib only)
├── contrast.py               # WCAG 2.1 contrast auditor for CHR-01..12 & custom #HEX pairs
├── PLATFORM_GUIDE.md         # ChatGPT, Gemini/Imagen, Midjourney/Flux & Canva/Figma tips
├── categories/               # Broad single-word delta packs (12 live / 38 planned)
│   ├── _TEMPLATE.md          # Starter template for adding C11–C50 packs
│   ├── sports.md             # C01 — Sports
│   ├── movie.md              # C02 — Movie
│   ├── education.md          # C03 — Education
│   ├── music.md              # C04 — Music
│   ├── food.md               # C05 — Food
│   ├── technology.md         # C06 — Technology
│   ├── business.md           # C07 — Business
│   ├── fashion.md            # C08 — Fashion
│   ├── art.md                # C09 — Art
│   ├── gaming.md             # C10 — Gaming
│   ├── science.md            # C13 — Science
│   └── festival.md           # C24 — Festival
├── evals/
│   ├── README.md             # Eval runner instructions
│   └── cases.json            # 10 neutral pass/fail regression cases
├── images/
│   ├── problem-vs-solution.jpg
│   └── workflow-overview.jpg
├── AGENTS.md                 # Repository workflow rules for coding agents
├── LICENSE                   # MIT License
└── README.md                 # You are here
```

---

## Roadmap

- [x] Core PDIS v2.0 specification (`Stages 1–6`: semantic analysis, schools, pipelines, contrast lock, factual audit)
- [x] Intent, Context-to-Visual Elevation Engine & anti-slop quality passes (`Stages 7–8`)
- [x] Adaptive existing-image two-pass weighting, `R1`/`R2` tracks & single-image format lock (`Stage 9`)
- [x] Compact 50-category registry + dual low-latency lazy router (`Stage 10`)
- [x] First 12 broad live category packs (`C01`–`C10`, `C13`, `C24`)
- [x] Compact fast edition (`poster.lite.md`), `PLATFORM_GUIDE.md`, `categories/_TEMPLATE.md`
- [x] Standalone local router & validator (`router.py`) + 10-case eval suite (`evals/`)
- [x] WCAG 2.1 contrast checker (`contrast.py`), `CRITIQUE_MODE` (0–100 scorecard) & GitHub Actions CI
- [x] Campaign multi-ratio mode, print-readiness safe areas, and multilingual/RTL safety
- [x] MIT `LICENSE`
- [ ] Remaining 38 planned broad packs (`C11`–`C50`)
- [ ] Verified before/after showcase gallery from re-runs on v2.0

---

## Contributing

Contributions—especially new broad packs from `C11`–`C50`—are welcome!

1. Copy [`categories/_TEMPLATE.md`](categories/_TEMPLATE.md) to `categories/<exact-name-from-Stage-10-table>.md` (keep it broad and single-word, `<= ~55 lines`, delta-only).
2. Flip its status from `PLANNED` to `LIVE` in [`poster.md`](poster.md), [`poster.lite.md`](poster.lite.md), and the **Live Packs** table in this `README.md` in the same pull request.
3. Run `python router.py --validate` to verify 50 rows, file sync, and zero keyword collisions.
4. Keep anti-trigger references pointing to valid `C01`–`C50` IDs and avoid test-specific hardcoded examples.

---

## Star History

<a href="https://star-history.com/#shaikwasimjaffer/Poster-Design-Intelligence-System&Date">
  <img src="https://api.star-history.com/svg?repos=shaikwasimjaffer/Poster-Design-Intelligence-System&type=Date" width="100%" alt="Star History Chart">
</a>

---

## License

Released under the [MIT License](LICENSE).
