# Companion skills

Six complete upstream skills are kept in `vendor/companions/`. Read the one `GUIDE.md` that matches, then follow it. Paths inside a guide are relative to that guide's own folder; `../<name>/` means a neighbour in `vendor/companions/`. A guide may say to "activate" another skill: open that folder's `GUIDE.md` instead. Where a guide calls `ui-ux-pro-max` or `search.py`, use `KUI design` or `KUI find`.

| Folder | For | Offline scripts |
|---|---|---|
| `design` | Logos, corporate identity, icons, social images; also routes to the others | `scripts/logo/search.py`, `scripts/cip/search.py`, `scripts/cip/render-html.py` |
| `brand` | Voice, messaging, brand guidelines, asset checks | `extract-colors.cjs`, `validate-asset.cjs`, `inject-brand-context.cjs`, `sync-brand-to-tokens.cjs` |
| `design-system` | Three-layer tokens, component specifications, slide data | `generate-tokens.cjs`, `validate-tokens.cjs`, `search-slides.py`, `slide-token-validator.py` |
| `ui-styling` | shadcn/ui, Tailwind, canvas visuals, bundled fonts | `tailwind_config_gen.py`, `shadcn_add.py` (calls the shadcn CLI) |
| `slides` | HTML presentations with charts | uses `design-system` |
| `banner-design` | Social, advertising, web and print banners | none |

## Finished examples and the original design workflow

`vendor/showcase/` holds the parts of ui-ux-pro-max that show finished work. Open a page in a browser to see the level to aim for; do not copy one into a product.

| Folder | What it is |
|---|---|
| `projects/` | Finished pages: healthcare dashboard, SaaS landing page, dark portfolio |
| `preview/` | A playful mobile app screen |
| `stack/` | The plan, commit, build, see, review workflow, a design-review agent and `scripts/design-audit.mjs` (needs Node and Playwright) |
| `gallery/` | Source of a Next.js style gallery (needs `npm install`) |
| `docs/` | Typing Korean, Japanese and Chinese in custom inputs |

## Ask the user first

- `design/scripts/logo/generate.py`, `cip/generate.py` and `icon/generate.py` send the prompt to an outside AI service, need the user's API key and can cost money. Offer an SVG drawn in code as the free alternative.
- `design-system/scripts/fetch-background.py` and `generate-slide.py` refer to online images. Check the source and licence of anything that ends up in the result.
- `shadcn_add.py` and `sync-brand-to-tokens.cjs` change files in the current project.

The fonts in `ui-styling/canvas-fonts/` are for Latin text. For Korean use the pairs in `data/ko-fonts.json`.
