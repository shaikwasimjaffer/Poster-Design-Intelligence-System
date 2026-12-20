# Repository Workflow Rules

1. **Auto-Push After Every Update:** After completing and verifying any update to this repository (`Poster-Design-Intelligence-System`), stage the intended changes, create a clear concise commit message, and run `git push origin main` so GitHub stays up to date automatically.
   - Never force-push or rewrite published history.
   - Never stage or push secrets, credentials, or unrelated temporary files.
2. **Broad Category Architecture:** Keep `categories/*.md` filenames broad and single-word (e.g., `sports.md`, `movie.md`, `education.md`, `music.md`, `food.md`). Put deep sub-genre personalization inside `poster.md.txt` and each category file's Sub-Genre Personalization Matrix. Use `categories/_TEMPLATE.md` for new packs.
3. **Keep Registry Synced & Validated:** Whenever a category `.md` file is added, renamed, or removed, update the Stage 10 `C01`–`C50` table in `poster.md.txt`, the compact live list in `poster.lite.md`, and the live table in `README.md` in the same commit, then run `python router.py --validate`.
4. **Domain Neutrality:** Never hardcode test-specific event names, brands, slogans, or landmark examples into the core rules of `poster.md.txt`, `poster.lite.md`, or `categories/*.md`.
