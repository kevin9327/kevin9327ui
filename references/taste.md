# Making it look good, not only correct

The database gives colours, sizes and rules that are safe. Safe alone looks plain: a mint page, a blue button and outlined boxes everywhere. This step is what turns those rules into a screen someone remembers. Do it before writing any code, and again after seeing the first version.

## 1. Commit to one idea

`DESIGN.md` has a "분위기 / Feel" part with a direction. A direction is not a design yet. Answer these in one line each and write the answers into `DESIGN.md`:

- **Who opens this, and in what mood?** A parent with a feverish child at 8 in the morning. A line worker glancing from two metres away.
- **What do they want to know first?** Put that answer at the top as a sentence or a large number, before any form or menu.
- **What is this product made of?** Its name, place, goods, tools, paper forms. Take the picture from there, never from stock ideas about the industry. "새싹숲" gives a forest; "healthcare" only gives a blue cross.
- **What is the one thing people will remember?** One element. Everything else stays quiet so that it can be heard.

The signature works best when it carries information. In `examples/clinic-booking` the forest is not a banner: the sun moves to the hour the parent picks.

## 2. Build with these habits

- **Fill and space before outlines.** A border on every box is the quickest way to look like a wireframe. Outline text inputs and the selected item; let choices be soft fills.
- **Contrast in size.** One element clearly largest, most text at body size, very little in between.
- **Draw it.** When there are no photos, build simple SVG objects from flat shapes with one light direction and one palette. An empty grey box or an emoji is not a placeholder for a picture.
- **Few colours, used in quantity.** One main colour, neutrals tinted towards it, one warm accent inside the illustration.
- **Let the button say what will happen.** "12월 31일 오전 10:00 예약하기" beats "확인".
- **One moment of motion** tied to the signature; none elsewhere. Respect reduced motion.
- **Finish the end.** The confirmation screen is the one people screenshot. Give it as much care as the first.

## 3. Look at it, then change it

Open the running screen and take screenshots at 375px and at desktop width, light and dark. Judge the picture, not the code:

1. Squint. Is there one clear thing, or an even grid of boxes?
2. Cover the name. Could this be any other product? If so, the signature is too weak.
3. Compare it with a finished page in `vendor/showcase/projects/` or `vendor/showcase/preview/`. Which one would you rather use?
4. Remove one decoration.

Fix what you see and take the screenshots again. Expect two or three rounds; the first version is never the one to hand over.

## Habits that make a page look machine-made

Purple gradients. Glass cards floating over a blur. Cream, serif and terracotta for anything "warm". Three equal cards with an icon, a heading and two lines. A pill badge above every heading. Four equal number tiles on every dashboard. Emoji as icons. The same corner radius and shadow on everything. If the request leads to one of these, it needs a reason from the product itself.

The original workflow this is based on is in `vendor/showcase/stack/docs/WORKFLOW.md`, and its review checklist in `vendor/showcase/stack/claude/agents/design-review.md`.
