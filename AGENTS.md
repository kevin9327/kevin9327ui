# kevin9327ui for agents

If your tool loads skills, `SKILL.md` is the entry point. If it does not, read `SKILL.md` first anyway: it is short and routes to everything else.

To use it from another project, add this line to that project's `AGENTS.md` or `CLAUDE.md`, with the real path:

> For any UI work, read `<path to this folder>/SKILL.md` and follow it.

## Changing this repository

- `vendor/` holds upstream files. Do not edit them; put changes in `scripts/kuilib/` or `data/`.
- `brands/` is an optional local add-on. It is not part of this repository and must stay out of git.
- Korean words live in `data/ko-products.json` and `data/ko-terms.txt`; screens in `data/screens.json`; Korean font pairs in `data/ko-fonts.json`.
- Run `python -m unittest discover -s tests` after any change.
