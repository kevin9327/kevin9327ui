# Korean UI rules

`KUI design` already writes the numbers below into DESIGN.md. Read this when building the screen or fixing an existing one.

## Type

- Line breaks: `word-break: keep-all; overflow-wrap: anywhere;`. The first keeps words whole; the second stops long URLs and product codes from overflowing. Use both.
- Line height: 1.6-1.7 for body, 1.3-1.4 for headings, about 1.5 in dense tables. Hangul fills its box, so Latin values look cramped.
- Letter spacing: 0 for body. Headings no tighter than -0.02em. A -0.04em value copied from an English design makes syllables touch.
- Emphasis by weight or colour. Hangul fonts have no real italic, so browsers slant them badly. Uppercase labels do nothing in Hangul.
- Line length: 35-45 Hangul characters. `max-width: 65ch` is measured in Latin digits and comes out near 32 Hangul characters.
- Smallest sizes: 12px in dense tools, 13-14px elsewhere, 22px on a kiosk.
- Fonts must include Hangul. Inter, Geist or Playfair alone fall back to the system font. Load a subset or variable web font; a full Korean font file is several megabytes.
- Numbers that change or line up: `font-variant-numeric: tabular-nums`.

## Wording

- Choose one voice and keep it: 해요체 for most apps, 합니다체 for finance, medical, public and legal.
- Buttons name the action: 저장하기, 예약하기. Avoid a bare 확인 when the result is not obvious.
- Errors: what failed, then what to do. "인터넷이 끊겼어요. 연결한 뒤 다시 눌러 주세요."
- Particles after a variable break (철수이가). Use 님, a label ("담당: 철수"), or choose the particle by final consonant.
- Avoid double passives and translated phrasing: 되어집니다, 에 대하여, 을 통하여.

## Formats

| Item | Format |
|---|---|
| Money | 12,000원 |
| Date | 2026년 12월 26일(토), short 12.26(토) |
| Time | 오후 3:20; 24-hour only in tools and logs |
| Phone | 010-1234-5678, and accept input without hyphens |
| Name | One field. Do not split family and given name |
| Address | Postcode search first, then the detailed address |

## Input

- While Hangul is being composed, Enter confirms the letter. Ignore it when `event.isComposing || event.keyCode === 229`, or a chat sends early or twice.
- Do not filter or limit length on every keystroke during composition; wait for `compositionend`.
- Search should tolerate spaces (강남역 / 강남 역). Matching on initial consonants (ㄱㄴㅇ) helps in contact and product lists.
- Phone, card and code fields: `inputmode="numeric"`, plus `autocomplete="one-time-code"` for SMS codes.

## Kiosk

- Confirm the real resolution, orientation and viewing distance first.
- Body 28px or larger and buttons 80px or taller at 1080px width; main actions in the lower half so a seated person can reach them.
- Return to the start screen after inactivity, with a warning, and clear what the last person entered.
- Give every spoken guide the same text on screen, and always show a way to call staff.
- For a public kiosk in Korea, check the current accessibility rules that apply to it. This file does not cover the law.
