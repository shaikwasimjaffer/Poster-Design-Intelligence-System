# Platform Adapter Guide (PDIS v2.0)

Short cheat-sheet for getting the sharpest results from `poster.md.txt` (or `poster.lite.md`) across different AI image tools.

---

## 1. ChatGPT (GPT Image)
- **Fastest setup:** Upload `poster.lite.md` (or `poster.md.txt` for full depth) + only the relevant `categories/*.md` packs.
- **Avoid pixel-cloning on `Track R2: REDESIGN`:** When you attach an existing poster, ChatGPT's image editor strongly copies pixels, colors, and borders by default. Explicitly say:
  > *"Generate a brand-new image from Template D2 — do NOT edit or trace the uploaded poster."*
  Even cleaner: copy Template D2 into a **fresh chat** with no image attached (unless a real human face or brand logo must match pixel-for-pixel).
- **Exact small text:** Keep dense metadata short or request a calm reserved band for post-layout typesetting in Canva/Figma.
- **Aspect ratio:** State `2:3 vertical poster` explicitly in the prompt (ChatGPT otherwise drifts to `1:1` square on short prompts).

## 2. Gemini / Imagen
- **Works great with `poster.lite.md`:** Fast instruction following with strong spatial negative-space adherence.
- **Aspect ratio:** Set the aspect ratio parameter/request explicitly (`3:4` or `2:3` portrait for print, `4:5` for social feed, `9:16` for story, `16:9` for banner).
- **Existing-image critiques:** Gemini is strong at comparing side-by-side drafts — remind it to check **factual honesty** (no invented dates/weekdays/buttons/logos) alongside visual polish, because polished hallucinations can look deceptively "complete."

## 3. Midjourney / Flux / Ideogram / Recraft
- **Paste ONLY Stage 6 Part 2 (or Stage 9 Part D)** — strip briefs, tables, Markdown headers, and internal IDs (`VS-*`, `CHR-*`, `C01`, `#HEX`).
- **Midjourney flags:** Translate aspect ratio to `--ar 2:3` (or `--ar 4:5`, `--ar 9:16`, `--ar 16:9`) and move banned tropes into `--no italics, slanted text, brackets, diagonal slashes, fake QR code, watermark, clutter`.
- **Ideogram / Recraft:** Best-in-class for exact quoted headline text; still verify every letter and digit after generation.
- **Flux:** Excels at photorealistic material grain (`PIPE-B`, `CRAFT` cues) and directional lighting (`LIGHT` cues); for dense multi-line text, generate clean copy space and overlay text afterward.

## 4. Canva / Figma / Affinity / Print Workflow (Highest Text Fidelity)
Use this hybrid workflow whenever **spelling, dates, non-Latin scripts, or sponsor logos** must be 100% print-verified:
1. Run PDIS and ask for **"artwork only with a calm, empty reserved copy zone (no text rendered)"**.
2. Import the generated artwork at `2:3` / `A4` / `A3` resolution.
3. Place the **verbatim locked copy** from the Stage 6 Brief (or Stage 9 Part B) into the reserved calm zone using real vector fonts, crisp `>= 8%` safe margins, and optional `3–5 mm` bleed for print.
4. Double-check date + weekday on a real calendar before publishing.
