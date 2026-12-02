# Azaliya95 — Hugo site

Design: the **Azaliya95 theme** in `themes/azaliya95/` (`theme = "azaliya95"` in `hugo.toml`). Content and business data stay in this project.

- `npm install` once, then `npm run dev` (Tailwind build + `hugo server`) or `npm run build` (production, minified).
- **Re-run `npm run css` after changing classes in theme layouts** and commit `themes/azaliya95/static/css/tailwind.css` — CI runs only `hugo`.

## Theme layout
- `themes/azaliya95/layouts/` — the static template converted to Hugo layouts/partials (header, footer, CTA, hero are partials).
- `themes/azaliya95/assets/` — the template's original CSS/JS/images, served unchanged at `/assets/…` (mounted in `themes/azaliya95/hugo.toml`). `assets/js/catalog.js` holds the catalog/product Alpine components.
- The template's original HTML pages, `components/` and `tools/build.py` remain in the theme root as the design reference; Hugo ignores them.

## Where content lives
- Business info: `data/settings.json`; menu + catalog categories: `data/nav.json`; FAQ (with topics): `data/faq.json`;
  advantages: `data/advantages.json`; extra service cards (delivery, plant selection): `data/offerings.json`; partners: `data/partners.json`.
- Products: `content/catalog/{category}/{slug}/` (images via `media.json`, local in dev, files.groznet.com in production).
- Services: `content/services/*` (`image`, `weight`, `steps`, `includes`); projects, blog, about, legal: `content/…`.
- Gallery: photos/videos inside the `content/gallery/` bundle. In production set `params.media_base` to serve them from files.groznet.com/azaliya95/gallery/.

## Placeholders to replace
`data/partners.json`, projects marked `demo: true` (Unsplash images via `data/images.json`), Yandex Metrika ID (`params.ym_id`), legal texts (need legal review). Forms are disabled per 152-ФЗ (contact page).
