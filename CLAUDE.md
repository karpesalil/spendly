# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A Flask expense-tracker learning project, built incrementally in guided steps (see the `# Step N` comments in `app.py` and `database/db.py`). Many routes and the database layer are intentionally unimplemented placeholders — don't assume missing functionality is a bug unless the current step calls for it.

## Commands

```bash
# Setup (Windows venv already present at venv/)
venv\Scripts\python.exe -m pip install -r requirements.txt

# Run the dev server — serves http://127.0.0.1:5001, debug/reload on
venv\Scripts\python.exe app.py

# Tests (pytest-flask is a dependency; no tests/ directory exists yet)
venv\Scripts\python.exe -m pytest
```

## Architecture

**Single-file Flask app.** `app.py` instantiates `Flask(__name__)` directly — no blueprints, no app factory. Routes for `/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete` are placeholders returning plain strings; they get real implementations in later steps.

**Database layer is a stub.** `database/db.py` is not yet implemented — it's meant to expose `get_db()` (SQLite connection, row_factory + foreign keys enabled), `init_db()` (create tables with `CREATE TABLE IF NOT EXISTS`), and `seed_db()` (sample data). The SQLite file (`expense_tracker.db`) is gitignored and created at runtime, not committed.

**Template inheritance.** `templates/base.html` is the shared layout (navbar, `<main>`, footer, `main.js` script tag) and defines four blocks every page can override: `title`, `head`, `content`, `scripts`. All page templates (`landing.html`, `register.html`, `login.html`, `terms.html`, `privacy.html`) extend it. The footer (including the Terms/Privacy links) lives only in `base.html`, not in individual page templates.

**Static assets: sitewide vs. page-specific.** `static/css/style.css` and `static/js/main.js` are loaded globally from `base.html` and hold shared design tokens (CSS custom properties for color/spacing/fonts in `style.css`'s `:root`) and cross-page styles/behavior. Pages that need their own styling/behavior (e.g. `landing.html`) instead add a page-specific file (`static/css/landing.css`, `static/js/landing.js`) and pull it in via their own `head`/`scripts` block override — they are not linked from `base.html`. Follow this split for new page-specific work rather than growing the shared files.

**Fonts/theme.** Google Fonts (`DM Serif Display` for headings, `DM Sans` for body) are loaded in `base.html`. The landing page additionally loads `Poppins` for its hero via its own `head` block.
