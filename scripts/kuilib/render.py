"""DESIGN.md text in the google-labs-code/design.md section order."""
from . import text as T
from .designmd import FORMAL, shadows


def _yaml(d):
    t = d["tokens"]
    q = lambda s: '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'
    out = ["---", "version: alpha", f"name: {q(d['name'])}", f"description: {q(d['request'])}", "colors:"]
    out += [f"  {k}: {q(v)}" for k, v in t["colors"].items()]
    other = "light" if d["dark"] else "dark"
    out += [f"  {other}:"] + [f"    {k}: {q(v)}" for k, v in (d["light"] if d["dark"] else d["night"]).items()]
    out.append("typography:")
    for name, v in t["typography"].items():
        out.append(f"  {name}:")
        out += [f"    {k}: {q(x) if isinstance(x, str) and not x[:1].isdigit() and x[:1] != '-' else x}" for k, x in v.items()]
    out += ["rounded:"] + [f"  {k}: {v}" for k, v in t["rounded"].items()]
    out += ["spacing:"] + [f"  {k}: {v}" for k, v in t["spacing"].items()]
    out.append("motion:")
    for k, (ms, ease) in t["motion"].items():
        out += [f"  {k}:", f"    duration: {ms}ms", f"    timingFunction: {q(ease)}"]
    out.append("components:")
    for name, v in t["components"].items():
        out.append(f"  {name}:")
        out += [f"    {k}: {q(x) if '{' in x else x}" for k, x in v.items()]
    return "\n".join(out + ["---", ""])


SHELLS = {
    "app": ("왼쪽 메뉴 240px, 위쪽 바 56px, 나머지는 작업 영역. 1024px 아래에서는 메뉴를 접습니다.",
            "240px sidebar, 56px top bar, the rest is workspace. Collapse the sidebar below 1024px."),
    "table": ("검색·필터 줄은 고정하고 표만 스크롤합니다. 768px 아래에서는 표를 카드로 바꿉니다.",
              "Pin search and filters; scroll only the table. Below 768px turn rows into cards."),
    "form": ("한 줄에 입력칸 하나, 폭은 최대 640px. 짧은 값끼리만 나란히 둡니다.",
             "One field per row, 640px maximum. Pair only short related values."),
    "mobile": ("좌우 여백 16px, 노치와 홈 막대 영역을 비우고 주 버튼은 엄지가 닿는 아래쪽에 둡니다.",
               "16px side gutters, respect safe areas, keep the primary action within thumb reach."),
    "chat": ("대화 목록만 스크롤하고 입력창은 아래에 고정합니다. 말풍선 폭은 화면의 75%까지.",
             "Scroll the messages only; pin the composer. Bubbles take at most 75% of the width."),
    "map": ("데스크톱은 목록과 지도를 나란히, 모바일은 지도 위에 올라오는 시트로 둡니다.",
            "Desktop: list beside map. Mobile: a sheet over the map."),
    "page": ("본문 최대 폭 1200px, 글은 720px. 구역마다 배치를 바꿔 똑같은 카드 줄이 이어지지 않게 합니다.",
             "1200px content width, 720px for text. Vary section layouts; avoid repeated card rows."),
    "kiosk": ("서서 팔을 뻗어 쓰는 화면입니다. 실제 해상도와 방향을 먼저 확인하고, 주요 버튼은 아래 절반에 둡니다.",
              "Used standing, at arm's length. Confirm the real resolution and orientation first; keep primary buttons in the lower half."),
}
STATES = (
    ("loading", "1초 안에 끝나면 표시하지 않고, 넘으면 실제 배치와 같은 뼈대를 보여 줍니다.", "Under 1s show nothing; beyond that show a skeleton that matches the real layout."),
    ("empty", "왜 비었는지와 지금 할 수 있는 행동 하나를 줍니다.", "Say why it is empty and give one action."),
    ("error", "무엇이 안 됐는지, 입력은 남아 있는지, 다음에 할 일을 적습니다.", "Say what failed, whether input is kept, and what to do next."),
    ("offline", "마지막으로 받은 내용을 남기고 언제 기준인지 적습니다.", "Keep the last content and state its time."),
    ("no permission", "막힌 이유와 누구에게 요청할지 알려 줍니다.", "Explain why and whom to ask."),
    ("success", "바뀐 결과를 그 자리에서 보여 주고, 되돌릴 수 있으면 되돌리기를 붙입니다.", "Show the result in place, with undo when possible."),
)


def design_md(d):
    ko = d["korean"]
    L = lambda a, b: a if ko else b
    t, raw, col = d["tokens"], d["raw"], d["tokens"]["colors"]
    formal = any(w in d["product"]["name"] for w in FORMAL)
    out = [_yaml(d), f"# {d['name']}", "", "## Overview", ""]
    screens = ", ".join(s["ko"] if ko else s["en"] for s in d["screens"])
    out += [L(f"- 요청: {d['request']}", f"- Request: {d['request']}"),
            L(f"- 제품 유형: {d['product']['name']}", f"- Product type: {d['product']['name']}"),
            L(f"- 화면: {screens}", f"- Screens: {screens}"),
            L(f"- 기기: {d['device']} / 밀도 {d['density']} (1 여유 - 10 빽빽)", f"- Device: {d['device']} / density {d['density']} (1 airy - 10 dense)"),
            f"- {L('바탕 규칙', 'Base rules') if d['plain'] else L('스타일', 'Style')}: {raw['style']['name']} — {raw['style']['keywords']}"]
    if d["ref"]:
        out.append(L(f"- 형태 참고: {d['ref']}의 모서리와 제목 조판만 참고했습니다. 색, 로고, 글꼴은 가져오지 않습니다.",
                     f"- Shape reference: corner and heading treatment only from {d['ref']}. No colours, logos or fonts are copied."))
    m, i = d["direction"], 0 if ko else 1
    out += ["", L(f"### 분위기: {m['ko']}", f"### Feel: {m['en']}"), "",
            f"- {m['tone'][i]}",
            L(f"- **기억에 남을 한 가지:** {m['signature'][0]} 힘은 여기에만 주고 나머지는 조용하게 둡니다.",
              f"- **The one memorable thing:** {m['signature'][1]} Spend the boldness here and keep everything else quiet."),
            L(f"- 그림: {m['imagery'][0]}", f"- Imagery: {m['imagery'][1]}"),
            L(f"- 피할 것: {m['avoid'][0]}", f"- Avoid: {m['avoid'][1]}"),
            L("- 위 내용은 방향입니다. 만들기 전에 이 서비스의 이름, 장소, 물건에서 구체적인 장면 하나를 정해 여기에 적습니다.",
              "- This is a direction. Before building, choose one concrete scene from this product's own name, place or goods and write it here."),
            "", "## Colors", "",
            L("코드에는 색 값 대신 토큰 이름을 씁니다. 아래 비율은 실제로 잰 값입니다.", "Use token names in code, not raw values. Ratios below are measured."), "",
            L("| 쓰임 | 배경 | 글자 | 대비 |", "| Use | Background | Text | Contrast |"), "|---|---|---|---|"]
    from .color import contrast
    for label, b, f in ((L("본문", "Body"), "background", "foreground"), (L("보조 글", "Secondary text"), "surface", "muted-foreground"),
                        (L("주 버튼", "Primary button"), "primary", "on-primary"), (L("강조", "Accent"), "accent", "on-accent"),
                        (L("링크", "Link"), "background", "link"), (L("오류", "Error"), "error", "on-error")):
        out.append(f"| {label} | `{b}` {col[b]} | `{f}` {col[f]} | {contrast(col[b], col[f]):.1f}:1 |")
    out += ["", L("- 주 색상은 한 화면에서 가장 중요한 행동 하나에만 씁니다.", "- Reserve the primary colour for the one most important action per screen."),
            L("- 입력칸 테두리는 `border-strong`(3:1 이상), 단순 구분선은 `border`를 씁니다.", "- Inputs use `border-strong` (3:1 or better); plain dividers use `border`."),
            L("- 상태는 색만으로 알리지 않고 글자나 아이콘을 함께 둡니다.", "- Never signal status by colour alone."),
            "", "## Typography", "",
            L(f"제목 {d['fonts']['heading']}, 본문 {d['fonts']['body']}, 코드 {d['fonts']['mono']}. {d['fonts']['why']}.",
              f"Headings {d['fonts']['heading']}, body {d['fonts']['body']}, code {d['fonts']['mono']}. {d['fonts']['why']}."), ""]
    if ko:
        out += ["- `word-break: keep-all`과 `overflow-wrap: anywhere`를 함께 씁니다. 단어 중간에서 줄이 끊기지 않고, 긴 주소는 넘치지 않습니다.",
                "- 한글 자간은 -0.02em보다 좁히지 않습니다. 영문 디자인의 -0.04em을 그대로 쓰면 글자가 붙습니다.",
                "- 한글에 기울임꼴을 쓰지 않습니다. 강조는 굵기나 색으로 합니다.",
                "- 숫자가 바뀌거나 세로로 비교되는 곳은 `number` 토큰(고정폭 숫자)을 씁니다.",
                "- 제목은 뜻이 끊기는 곳에서 줄을 나누고, 조사 하나만 다음 줄에 남기지 않습니다."]
    else:
        out += ["- Use the `number` token (tabular figures) wherever numbers change or align.", "- Keep body lines around 60-75 characters."]
    out += ["", "## Layout", ""]
    out += [f"- {s}: {L(*SHELLS[s])}" for s in dict.fromkeys((["kiosk"] if d["device"] == "kiosk" else []) + [x["shell"] for x in d["screens"]])]
    out += [L("- 간격은 `spacing` 토큰만 씁니다. 관련된 것은 가깝게, 다른 묶음은 두 단계 이상 멀게 둡니다.",
              "- Use `spacing` tokens only: related items close, separate groups at least two steps apart."),
            L(f"- 누르는 영역은 최소 {'80px' if d['device'] == 'kiosk' else '44px'}입니다. 보이는 크기가 작으면 여백으로 채웁니다.",
              f"- Touch targets are at least {'80px' if d['device'] == 'kiosk' else '44px'}; pad smaller visuals."),
            "", "## Elevation & Depth", ""]
    sh = shadows(d, col)
    out += [L("그림자를 쓰지 않고 배경색 차이와 테두리로 층을 나눕니다.", "No shadows; separate layers with surface colour and borders.")] if d["shadow"] == "none" else \
        [L(f"- 카드: `{sh[0]}`", f"- Card: `{sh[0]}`"), L(f"- 떠 있는 메뉴: `{sh[1]}`", f"- Menus: `{sh[1]}`"), L(f"- 대화상자: `{sh[2]}`", f"- Dialogs: `{sh[2]}`")]
    out += ["", "## Shapes", "", L(f"기본 모서리 {d['radius']}px, 카드와 대화상자 {t['rounded']['lg']}. 안쪽 모서리는 바깥보다 작게 합니다.",
                                  f"Base radius {d['radius']}px, cards and dialogs {t['rounded']['lg']}. Inner corners are smaller than outer ones."),
            "", "## Motion & Micro-interaction", "",
            L("- 누름 반응 `fast`, 열고 닫기 `base`, 화면 전환 `slow`. 위치와 투명도만 움직입니다.", "- Press `fast`, open/close `base`, page change `slow`. Animate transform and opacity only."),
            L("- '동작 줄이기' 설정에서는 이동을 없애고 결과만 바로 보여 줍니다.", "- Under reduced motion, skip movement and show the result.")]
    if raw.get("motion_snippet"):
        s = raw["motion_snippet"]
        out += ["", f"GSAP ({s.get('Category')}, {s.get('Intensity Tier')}):", "", "```js", s.get("GSAP Snippet", ""), "```"]
    out += ["", "## Voice & Content Strategy", ""]
    if ko:
        out += [f"- 말투는 {'합니다체' if formal else '해요체'}로 통일합니다. 버튼은 '저장하기'처럼 동작으로 적습니다.",
                "- 오류는 '무엇이 안 됐는지 + 어떻게 하면 되는지' 순서로 적고 사용자를 탓하지 않습니다.",
                "- 금액 12,000원, 날짜 2026년 12월 26일(토), 시간 오후 3:20 형식으로 통일합니다.",
                "- 이름 뒤 조사가 어색해지지 않게 '님'을 붙이거나 문장을 바꿉니다."]
    else:
        out += ["- Buttons name the action ('Save changes'), and the same action keeps the same name everywhere.", "- Errors say what failed and what to do next, without blame."]
    out += ["", "## Components", "", L("값은 맨 위 `components` 토큰에 있습니다. 토큰으로 적을 수 없는 규칙만 여기에 둡니다.", "Values live in the `components` tokens; only rules that tokens cannot express are here."), "",
            *([L("- 테두리 대신 면과 여백으로 나눕니다. 선택지, 카드, 보조 버튼은 `muted` 면으로 채우고 테두리를 두지 않습니다.",
                 "- Separate with fill and space, not outlines. Choices, cards and secondary buttons are `muted` fills without borders."),
               L("- 테두리는 글을 쓰는 입력칸(`border-strong`)과 지금 고른 항목(`primary` 2px)에만 씁니다.",
                 "- Outlines are only for text inputs (`border-strong`) and the selected item (2px `primary`)."),
               L("- 면 위에 면을 겹치면 색을 한 단계 바꿉니다. 같은 색 카드 안에 같은 색 버튼을 넣지 않습니다.",
                 "- A fill on a fill moves one step in colour; never the same tone inside itself.")] if d["filled"] else
              [L("- 보조 버튼과 입력칸은 1px `border-strong` 테두리를 둡니다.", "- Secondary buttons and inputs carry a 1px `border-strong` border.")]),
            L("- 초점은 3px `ring` 테두리를 2px 띄워 그립니다. 지우지 않습니다.", "- Focus is a 3px `ring` outline with a 2px offset. Never remove it."),
            L("- 오류 입력칸은 `error` 테두리, 아이콘, 아래쪽 설명을 함께 씁니다.", "- Invalid inputs combine an `error` border, an icon and text below."),
            L("- 처리 중 버튼은 폭을 유지한 채 잠그고 '저장 중'처럼 글자를 바꿉니다.", "- A busy button keeps its width, locks, and changes its label."),
            L("- 아이콘은 한 세트만 쓰고 이모지로 대신하지 않습니다.", "- Use one icon set; never substitute emoji."),
            "", "## Do's and Don'ts", ""]
    for s in d["screens"]:
        out += [f"- {L('할 것', 'Do')}: {x}" for x in s["do_ko" if ko else "do_en"][:1]]
        out += [f"- {L('하지 말 것', 'Do not')}: {x}" for x in s["dont_ko" if ko else "dont_en"][:1]]
    if raw.get("anti_patterns"):
        out.append(f"- {L('이 업종에서 피할 것', 'Avoid in this category')}: {raw['anti_patterns']}")
    out += ["", "## Screens", ""]
    for s in d["screens"]:
        out += [f"### {s['ko'] if ko else s['en']} (`{s['id']}`)", "",
                f"- {L('영역 순서', 'Regions')}: {' → '.join(s['regions'])}", f"- {L('부품', 'Components')}: {', '.join(s['components'])}",
                f"- {L('꼭 그릴 상태', 'States to design')}: {', '.join(s['states'])}"]
        out += [f"- {L('할 것', 'Do')}: {x}" for x in s["do_ko" if ko else "do_en"]]
        out += [f"- {L('하지 말 것', 'Do not')}: {x}" for x in s["dont_ko" if ko else "dont_en"]] + [""]
    out += ["## States", ""] + [f"- **{n}**: {L(a, b)}" for n, a, b in STATES] + [""]
    return "\n".join(out)
