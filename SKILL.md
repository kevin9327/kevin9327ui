---
name: kevin9327ui
description: "UI/UX design system and screen builder that understands Korean and English requests. Use whenever a task changes how something looks or is used: designing or building a web page, app screen, dashboard, admin table, form, chat, booking, checkout, kiosk or landing page; choosing colours, fonts, spacing or components; writing DESIGN.md or design tokens; reviewing or fixing an existing UI; or making logos, banners, icons, slides. Also for Korean requests such as 화면 만들어줘, 디자인해줘, UI 개선, 예쁘게, 홈페이지, 대시보드, 관리자 페이지, 키오스크 화면, 앱 디자인, 색 추천, 폰트 추천, 시안. Turns one sentence into DESIGN.md, tokens.css and a preview, with measured contrast and Korean typography rules."
license: MIT
---

# kevin9327ui

One command, `scripts/kui.py`, sits on top of the full ui-ux-pro-max database (194 product types, 141 UX rules, 23 framework guides), 35 app-screen specifications and Korean typography rules. Python 3.9+, no packages to install. Below, `KUI` means `python "<this skill's folder>/scripts/kui.py"`. Run it from the user's project, not from the skill folder.

## Pick the path

| The user wants | Do this |
|---|---|
| A new screen, page or app | "New design" below |
| A change in a project that already has a look | "Existing project" below. Do not generate a new system over it |
| An answer about UX, charts, icons, fonts or a framework | `KUI find "<question>"`, optionally `--domain` or `--stack` |
| The rules for one kind of screen | `KUI screen <id or words>`; all ids: `KUI screen --list` |
| "Like <some known product>" | If `brands/GUIDE.md` exists in this skill's folder, follow it. Otherwise use what you know of that product's layout and density, never its logo, name, licensed font or exact colours |
| A review of a DESIGN.md | `KUI check DESIGN.md` |
| Logo, corporate identity, banner, icon, slides, shadcn/Tailwind | Read `references/companions.md` |

## New design

1. Generate, passing the user's own words. Korean works as it is; do not translate first.
   ```
   KUI design "병원 예약 앱" --out .
   ```
   This writes `DESIGN.md`, `design/tokens.css` and `design/preview.html`. It refuses to replace existing files; use `--force` only when the user agreed to replace them.
2. Read the short report it prints before going on. It is a guess made from words, and you know more about the project than it does:
   - `product ... GUESS` or a wrong product: rerun with `--product "<name>"` (`KUI products <words>` lists them).
   - `screens ... ASSUMED` or a missing screen: rerun with `--screen dashboard,list-table,detail`.
   - `ignored`: words it did not understand. Handle them yourself or rephrase.
   - `PROBLEM`: fix before building.
3. Steer when the user gave more detail: `--primary "#0F766E"` for a brand colour, `--mode dark`, `--device kiosk`, `--density 1-10`, `--name "<service name>"`.
4. Decide what it looks like. Read `references/taste.md`, then replace the general direction in the "분위기 / Feel" part of `DESIGN.md` with one concrete idea taken from this product's own name, place or goods. Skipping this gives a correct screen that nobody finds attractive. If the direction itself is wrong, rerun with `--look <id>` (`KUI design --help` lists them).
5. Build the real screen from `DESIGN.md`. Import `design/tokens.css` and use its variables instead of raw colour values, so a later colour change stays a one-line edit. For the framework in use, check `KUI find "<topic>" --stack react` (or nextjs, vue, flutter, swiftui, wpf, ...).
6. Build the states listed under each screen (loading, empty, error and so on). They are what a generated UI usually lacks.
7. Look at the result in a browser at the target size, plus 375px wide for the web. Improve what looks plain or crowded and look again, at least twice; `references/taste.md` part 3 says what to look for. Then run through `references/review.md` before saying it is finished.

The preview shows tokens and rough layouts with sample data. It is a direction to discuss, not the finished screen: replace every sample name, number and placeholder box with the project's real content. For a finished screen built this way, with every state wired up, see `examples/clinic-booking/`.

## Existing project

1. If there is a `DESIGN.md`, follow it. Otherwise read the project's own theme files and components and treat those as the design system.
2. Use `KUI find` and `KUI screen` for the specific thing being changed.
3. Change only what was asked. A request to fix one screen is not permission to restyle the others.

## Korean interfaces

Read `references/korean-ui.md` whenever the UI contains Korean. English-first defaults break Hangul in ways that are easy to miss: words split mid-line, letter spacing too tight, fake italics, and Enter sending a half-typed message.

## Honesty

- `find` prints `No match` when the data has nothing. Follow its `see also` line if there is one; otherwise say so and answer from your own judgement; do not present that as a database result.

## More detail, only when needed

- `references/taste.md`: choosing one idea and judging the result by eye
- `references/korean-ui.md`: Korean type, spacing, wording, input
- `references/review.md`: final check before delivery
- `references/companions.md`: the six companion skills and their scripts
- `vendor/uupm/GUIDE.md` and `vendor/uupm/references/`: the original ui-ux-pro-max guide and its complete rule text
