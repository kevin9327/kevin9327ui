# Before you say it is finished

Check on the running screen, not in the code. This list finds mistakes; whether the screen is attractive is judged with `taste.md`, part 3.

1. **One main action.** Looking at the screen for two seconds, is the next step obvious? Only one button uses the primary colour.
2. **Real content.** No sample names, invented numbers, fake reviews, lorem ipsum or empty image boxes left.
3. **States.** Loading, empty, error, disabled and long text all seen at least once. Try a 40-character name and a list with zero rows.
4. **Contrast.** Text 4.5:1, large text and control borders 3:1, in light and dark. `KUI check DESIGN.md` covers tokens; colours added in code need their own check.
5. **Keyboard and touch.** Tab reaches everything in order with a visible focus ring. Targets are 44px (80px on a kiosk). Nothing works by hover alone.
6. **Sizes.** 375px and the real target size, without sideways scrolling. On a phone the keyboard does not hide the field in use.
7. **Korean.** No word split across lines, no particle alone on a line, one voice throughout.
8. **Not generic.** Remove decoration that says nothing: a gradient blob, three identical icon cards, a badge above every heading, emoji as icons. Give the space to the product's real content.
9. **Motion.** Nothing moves without a reason, and reduced motion still shows the result.
10. **Scope.** Only what was asked has changed.

The complete rule text is in `vendor/uupm/references/pro-rules.md` and `quick-reference.md`.
