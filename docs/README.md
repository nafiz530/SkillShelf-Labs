# 🌐 Gallery site (GitHub Pages)

This folder is the SkillShelf Labs gallery site: a fast, dependency-free, single-page site with search, category and level filters, and a one-click **Copy skill link** button on every skill card.

The site is generated from the same data as the repo's skill tables: `scripts/build_index.py` writes the full skill catalog into `docs/index.html` between `<!-- CATALOG:START/END -->` markers. Nothing is maintained by hand, so the site can never drift from the tables.

## Turn it on (one-time, ~30 seconds)

1. Open the repository on GitHub: **Settings → Pages**.
2. Under **Build and deployment → Source**, pick **Deploy from a branch**.
3. Set **Branch** to `main` and the folder to `/docs`.
4. Click **Save**.

The site goes live at `https://<owner>.github.io/SkillShelf-Labs/` within a minute or two.

## Update it

The site updates itself on the next `python scripts/build_index.py` run (locally or in CI) plus a push to `main` — the catalog JSON inside `index.html` is rewritten, GitHub Pages redeploys, done.

## What is inside

| File | Purpose |
|------|---------|
| `index.html` | The whole site: styles, filters, search, and copy buttons, no external assets |
| `about.html` | About the maker — Md. Nafiz, the founder and curator behind the library |
| `.nojekyll` | Tells GitHub Pages to serve files as-is, skipping Jekyll processing |

The copy buttons use the Clipboard API with a fallback for older browsers, so they work on modern mobile and desktop.
