# static-site-gen

A static site generator written in Python for the [Boot.dev](https://www.boot.dev) course. It turns Markdown files in `content/` into the HTML site in `docs/`.

The built site is hosted at [joshestus.tech/static-site-gen/](https://joshestus.tech/static-site-gen/) alongside the main hub in [joshestus-hub](https://github.com/JoshEstus/joshestus-hub).

## Build and test

```sh
./build.sh
./test.sh
python3 src/checklinks.py
```

`./build.sh` builds `docs/` for `/static-site-gen/`. Pass `/` (`./build.sh /`) to build for a site root.

## Shared styles and navigation

- `template.html` loads `https://joshestus.tech/shared.css`, `https://joshestus.tech/theme.js` and `https://joshestus.tech/favicon.*` from `joshestus-hub` so the forest colors, light/dark toggle, layout width, top bar, footer and favicons stay in sync across `joshestus.tech`.
- `static/index.css` holds only the styles specific to this course site (typography, code blocks, blockquotes, images and scrollbars).
- See [AGENTS.md](AGENTS.md) for contributor rules.
