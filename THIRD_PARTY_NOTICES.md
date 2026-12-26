# Third-party material

## ui-ux-pro-max-skill

- Source: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill, commit 90e9891
- Location: `vendor/uupm/`, `vendor/companions/`, `vendor/showcase/`
- Licence: MIT, full text in `vendor/LICENSE-ui-ux-pro-max`
- Changes: every `SKILL.md` was renamed to `GUIDE.md` so that agents load one skill instead of eight; test folders and one coverage file were left out. In `vendor/showcase/`, `CLAUDE.md` became `GUIDE.md`, the hidden folders and `.mcp.json` lost their leading dot so that no agent loads them by accident, and the screenshots of one worked audit, the npm lock file and a duplicate of `styles.csv` were left out. File contents are unchanged.
- `vendor/companions/ui-styling/` carries its own Apache License 2.0 text, and the fonts in its `canvas-fonts/` folder are under the SIL Open Font License; the licence files are next to them.

## DESIGN.md format

The section order and token names follow the DESIGN.md format from https://github.com/google-labs-code/design.md (Apache License 2.0). No code from that project is included.

## Fonts

No Korean font files are included. `tokens.css` links to fonts on jsDelivr and Google Fonts; check each font's licence before shipping it inside a product.
