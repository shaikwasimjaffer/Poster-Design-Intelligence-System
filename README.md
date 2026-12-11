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
2. Send your event details in plain English (for example: title, date, time, venue, and organizer).
3. Review the **Art Direction Brief** it outputs first—check that all your details are exact and nothing unwanted was added—then use the brief to generate your poster.

> **Tip:** If you leave out key details like the event type, venue, or date, the system automatically falls back to a clean Swiss typographic layout and asks you for the missing info instead of filling the poster with fake text.

---

## Files in This Repo

- [`poster.md.txt`](poster.md.txt) — Full PDIS v2.0 prompt specification (Stages 1–6).
- [`images/problem-vs-solution.jpg`](images/problem-vs-solution.jpg) — Visual comparison showing the problems PDIS solves.
- [`images/workflow-overview.jpg`](images/workflow-overview.jpg) — Overview of the 4-step workflow.
