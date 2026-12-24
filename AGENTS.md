# Working in static-site-gen

This repo holds Josh's Boot.dev static site generator and the built course site at `joshestus.tech/static-site-gen/`. Read [README.md](README.md) first.

## Rules

- Work on a branch named `feature/<agent>/<short-slug>`, for example `feature/claude/update-template`. Open a pull request to `main`.
- Do not push to `main` and do not merge. Josh reviews and merges. A merge to `main` deploys `docs/` to `joshestus.tech/static-site-gen/`.
- Keep `template.html` aligned with `joshestus-hub`:
  - Load `https://joshestus.tech/shared.css` before `/index.css`, and load `https://joshestus.tech/theme.js` in `<head>`.
  - Link the favicons from `https://joshestus.tech/favicon.ico`, `https://joshestus.tech/favicon.svg` and `https://joshestus.tech/apple-touch-icon.png`.
  - Keep `<header class="topbar">`, `<main>`, and `<footer class="site-footer">` matching `joshestus-hub/site/index.html`.
  - Use full `https://joshestus.tech/...` URLs for hub links in `template.html`, because `src/gencontent.py` adds the base path (`/static-site-gen/`) to every `href="/` and `src="/`.
  - Keep `aria-current="page"` on `Projects` for normal pages and omit it on `404.html`.
- Keep `static/index.css` scoped to course-site styles. Do not copy the shared palette or `.topbar` rules from `joshestus-hub/site/shared.css`.
- Rebuild `docs/` with `./build.sh` after changing `content/`, `static/`, `template.html` or `src/`.
- Run `./test.sh`, `python3 src/checklinks.py` and `git diff --check` before opening a pull request.
- Use simplified technical English in docs and pull requests: short sentences and active voice.
