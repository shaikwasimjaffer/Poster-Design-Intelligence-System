# Repository Workflow Rules

1. **Auto-Push After Every Update:** After completing and verifying any update to this repository (`chatgpt-poster-slop-remover`), stage the intended changes, create a clear concise commit message, and run `git push origin main` so GitHub stays up to date automatically.
   - Never force-push or rewrite published history.
   - Never stage or push secrets, credentials, or unrelated temporary files.
2. **Broad Category Architecture:** Keep `categories/*.md` filenames broad and single-word (e.g., `sports.md`, `movie.md`, `education.md`, `music.md`, `food.md`). Put deep sub-genre personalization inside `poster.md.txt` and each category file's Sub-Genre Personalization Matrix.
3. **Keep Registry Synced:** Whenever a category `.md` file is added, renamed, or removed, update the Stage 10 `C01`–`C50` table in `poster.md.txt` (`LIVE` / `PLANNED`) and the live list in `README.md` in the same commit.
