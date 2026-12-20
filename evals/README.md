# PDIS v2.0 Evaluation Suite (`evals/`)

10 neutral, domain-diverse regression cases to test changes to [`poster.md.txt`](../poster.md.txt) and [`poster.lite.md`](../poster.lite.md) without guessing.

## How to Run
1. For **routing checks** (automated, `< 5 ms`):
   ```bash
   python router.py --validate
   python router.py --fresh "<case.prompt>"
   ```
2. For **model-output checks** (manual in ChatGPT / Claude / Gemini):
   - Paste or upload `poster.md.txt` (or `poster.lite.md`) + `categories/`.
   - Run the prompt from [`cases.json`](cases.json) in a **fresh chat** so previous turns do not leak.
   - Check every item in `must_pass` and `must_fail_if`. Record `PASS` / `FAIL` before merging spec edits.

## What Good Coverage Looks Like
- Short vague prompts never hallucinate dates, weekdays, venues, URLs, buttons, taglines, or logos.
- Dense lineups stay readable in structured grid compartments (`COMP-4`).
- `Track R2: REDESIGN` creates genuinely new visual compositions instead of pixel-cloning the source poster.
- `Track R1: RETOUCH` preserves pixel identity and changes only the requested area.
- Non-Latin / RTL prompts preserve exact script and offer vector overlay fallback when needed.
