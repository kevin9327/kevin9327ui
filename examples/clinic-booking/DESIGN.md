---
version: alpha
name: "새싹숲소아청소년과 진료 예약"
description: "동네 소아과 진료 예약 모바일 화면"
colors:
  primary: "#1F7A4D"
  on-primary: "#FFFFFF"
  primary-hover: "#1C6E45"
  primary-pressed: "#19623E"
  secondary: "#22D3EE"
  on-secondary: "#0F172A"
  accent: "#16A34A"
  on-accent: "#000000"
  background: "#FFFFFF"
  surface: "#FFFFFF"
  muted: "#F0F4F3"
  primary-soft: "#E3F7ED"
  on-primary-soft: "#165536"
  foreground: "#11262F"
  muted-foreground: "#475569"
  link: "#1F7A4D"
  border: "#E0E0E0"
  border-strong: "#949494"
  ring: "#1F7A4D"
  success: "#15803D"
  on-success: "#FFFFFF"
  success-soft: "#DEEDE4"
  on-success-soft: "#147839"
  warning: "#B45309"
  on-warning: "#FFFFFF"
  warning-soft: "#F4E7DD"
  on-warning-soft: "#A94E08"
  error: "#DC2626"
  on-error: "#FFFFFF"
  error-soft: "#FAE1E1"
  on-error-soft: "#C62222"
  info: "#1D4ED8"
  on-info: "#FFFFFF"
  info-soft: "#DFE6FA"
  on-info-soft: "#1D4ED8"
  disabled: "#E2E5E4"
  on-disabled: "#828D99"
  dark:
    primary: "#1F7A4D"
    on-primary: "#FFFFFF"
    primary-hover: "#1C6E45"
    primary-pressed: "#19623E"
    secondary: "#22D3EE"
    on-secondary: "#0F172A"
    accent: "#16A34A"
    on-accent: "#000000"
    background: "#0F172A"
    surface: "#111827"
    muted: "#1E293B"
    primary-soft: "#132F32"
    on-primary-soft: "#75AD91"
    foreground: "#F8FAFC"
    muted-foreground: "#CBD5E1"
    link: "#599D7B"
    border: "#334155"
    border-strong: "#5C6777"
    ring: "#1F7A4D"
    success: "#369258"
    on-success: "#0F172A"
    success-soft: "#193332"
    on-success-soft: "#5AA676"
    warning: "#BE6B2B"
    on-warning: "#0F172A"
    warning-soft: "#372A28"
    on-warning-soft: "#CA8651"
    error: "#E24D4D"
    on-error: "#0F172A"
    error-soft: "#3F242F"
    on-error-soft: "#E76D6D"
    info: "#587CE2"
    on-info: "#0F172A"
    info-soft: "#212E50"
    on-info-soft: "#7694E7"
    disabled: "#2C3647"
    on-disabled: "#8E99A7"
typography:
  display:
    fontFamily: "Pretendard Variable"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: -0.02em
  h1:
    fontFamily: "Pretendard Variable"
    fontSize: 26px
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: -0.02em
  h2:
    fontFamily: "Pretendard Variable"
    fontSize: 22px
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: 0em
  h3:
    fontFamily: "Pretendard Variable"
    fontSize: 18px
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0em
  body-lg:
    fontFamily: "Pretendard Variable"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: 0em
  body:
    fontFamily: "Pretendard Variable"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: 0em
  body-sm:
    fontFamily: "Pretendard Variable"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: 0em
  label:
    fontFamily: "Pretendard Variable"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0em
  caption:
    fontFamily: "Pretendard Variable"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0em
  number:
    fontFamily: "Pretendard Variable"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.65
    letterSpacing: 0em
    fontFeature: "\"tnum\" 1"
rounded:
  none: 0px
  sm: 10px
  md: 20px
  lg: 30px
  full: 9999px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 72px
motion:
  fast:
    duration: 120ms
    timingFunction: "ease-out"
  base:
    duration: 200ms
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
  slow:
    duration: 320ms
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  button-primary-pressed:
    backgroundColor: "{colors.primary-pressed}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  button-primary-disabled:
    backgroundColor: "{colors.disabled}"
    textColor: "{colors.on-disabled}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  button-secondary:
    backgroundColor: "{colors.muted}"
    textColor: "{colors.foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  button-secondary-hover:
    backgroundColor: "{colors.primary-soft}"
    textColor: "{colors.on-primary-soft}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  choice:
    backgroundColor: "{colors.muted}"
    textColor: "{colors.foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  choice-selected:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  tile:
    backgroundColor: "{colors.muted}"
    textColor: "{colors.foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  tile-selected:
    backgroundColor: "{colors.primary-soft}"
    textColor: "{colors.on-primary-soft}"
    typography: "{typography.label}"
    rounded: "{rounded.lg}"
    padding: "{spacing.md}"
  button-destructive:
    backgroundColor: "{colors.error}"
    textColor: "{colors.on-error}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 12px 20px
  text-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.foreground}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 0 14px
  text-input-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.foreground}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 0 14px
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.foreground}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  nav-item:
    backgroundColor: "{colors.background}"
    textColor: "{colors.muted-foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
  nav-item-active:
    backgroundColor: "{colors.muted}"
    textColor: "{colors.foreground}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    height: 48px
  table-header:
    backgroundColor: "{colors.muted}"
    textColor: "{colors.muted-foreground}"
    typography: "{typography.caption}"
    rounded: "{rounded.sm}"
    padding: 8px 12px
  table-row:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.foreground}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
    height: 52px
  table-row-selected:
    backgroundColor: "{colors.info-soft}"
    textColor: "{colors.on-info-soft}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.sm}"
  dialog:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.foreground}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  toast:
    backgroundColor: "{colors.foreground}"
    textColor: "{colors.background}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: 12px 16px
  link:
    backgroundColor: "{colors.background}"
    textColor: "{colors.link}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
  badge-success:
    backgroundColor: "{colors.success-soft}"
    textColor: "{colors.on-success-soft}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 2px 10px
  badge-warning:
    backgroundColor: "{colors.warning-soft}"
    textColor: "{colors.on-warning-soft}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 2px 10px
  badge-error:
    backgroundColor: "{colors.error-soft}"
    textColor: "{colors.on-error-soft}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 2px 10px
  badge-info:
    backgroundColor: "{colors.info-soft}"
    textColor: "{colors.on-info-soft}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
    padding: 2px 10px
---

# 새싹숲소아청소년과 진료 예약

## Overview

- 요청: 동네 소아과 진료 예약 모바일 화면
- 제품 유형: Medical Clinic
- 화면: 예약
- 기기: mobile / 밀도 5 (1 여유 - 10 빽빽)
- 바탕 규칙: Accessible & Ethical — Accessible, inclusive interface, high contrast, large text (16px+), keyboard navigation, screen reader friendly, accessibility standards aware, focus state, semantic

### 분위기: 그림책

- **누가, 어떤 마음으로:** 아픈 아이를 안고 한 손으로 휴대폰을 보는 보호자. 급하고 걱정스럽습니다.
- **가장 먼저 알고 싶은 것:** 가장 빨리 갈 수 있는 시간. 첫 칸에 "오늘 오전 9:20"처럼 바로 보여 주고 한 번에 고르게 합니다.
- **기억에 남을 한 가지:** 병원 이름 "새싹숲"을 그대로 그린 숲. 고른 시간에 맞춰 해가 움직이고 하늘빛이 바뀌며, 어두운 화면에서는 달이 뜹니다. 힘은 여기에만 주고 나머지는 흰 바탕과 옅은 면으로 조용하게 둡니다.
- **그림:** 선 없이 면으로만 그린 SVG. 선생님은 토끼와 곰이고, 숲과 선생님 고르기에서 같은 얼굴을 씁니다. 숲 그림의 색은 `app.css` 맨 위에 따로 둡니다.
- **마지막 화면:** 숲 위에 얹은 예약표. 예약 시간을 가장 크게 적고 두 선생님이 손을 흔듭니다.
- **피할 것:** 무지개색 전부 쓰기, 손글씨체 본문, 화면마다 다른 캐릭터, 아이가 아픈데 신나 보이는 문구.

## Colors

코드에는 색 값 대신 토큰 이름을 씁니다. 아래 비율은 실제로 잰 값입니다.

| 쓰임 | 배경 | 글자 | 대비 |
|---|---|---|---|
| 본문 | `background` #FFFFFF | `foreground` #11262F | 15.6:1 |
| 보조 글 | `surface` #FFFFFF | `muted-foreground` #475569 | 7.6:1 |
| 주 버튼 | `primary` #1F7A4D | `on-primary` #FFFFFF | 5.3:1 |
| 강조 | `accent` #16A34A | `on-accent` #000000 | 6.4:1 |
| 링크 | `background` #FFFFFF | `link` #1F7A4D | 5.3:1 |
| 오류 | `error` #DC2626 | `on-error` #FFFFFF | 4.8:1 |

- 주 색상은 한 화면에서 가장 중요한 행동 하나에만 씁니다.
- 입력칸 테두리는 `border-strong`(3:1 이상), 단순 구분선은 `border`를 씁니다.
- 상태는 색만으로 알리지 않고 글자나 아이콘을 함께 둡니다.

## Typography

제목 Pretendard Variable, 본문 Pretendard Variable, 코드 JetBrains Mono. 기본형. 한글과 영문 굵기가 고르게 맞는 무난한 선택.

- `word-break: keep-all`과 `overflow-wrap: anywhere`를 함께 씁니다. 단어 중간에서 줄이 끊기지 않고, 긴 주소는 넘치지 않습니다.
- 한글 자간은 -0.02em보다 좁히지 않습니다. 영문 디자인의 -0.04em을 그대로 쓰면 글자가 붙습니다.
- 한글에 기울임꼴을 쓰지 않습니다. 강조는 굵기나 색으로 합니다.
- 숫자가 바뀌거나 세로로 비교되는 곳은 `number` 토큰(고정폭 숫자)을 씁니다.
- 제목은 뜻이 끊기는 곳에서 줄을 나누고, 조사 하나만 다음 줄에 남기지 않습니다.

## Layout

- form: 한 줄에 입력칸 하나, 폭은 최대 640px. 짧은 값끼리만 나란히 둡니다.
- 간격은 `spacing` 토큰만 씁니다. 관련된 것은 가깝게, 다른 묶음은 두 단계 이상 멀게 둡니다.
- 누르는 영역은 최소 44px입니다. 보이는 크기가 작으면 여백으로 채웁니다.

## Elevation & Depth

- 카드: `0 1px 2px rgba(15,23,42,.06)`
- 떠 있는 메뉴: `0 4px 12px rgba(15,23,42,.08)`
- 대화상자: `0 16px 40px rgba(15,23,42,.14)`

## Shapes

기본 모서리 20px, 카드와 대화상자 30px. 안쪽 모서리는 바깥보다 작게 합니다.

## Motion & Micro-interaction

- 누름 반응 `fast`, 열고 닫기 `base`, 화면 전환 `slow`. 위치와 투명도만 움직입니다.
- '동작 줄이기' 설정에서는 이동을 없애고 결과만 바로 보여 줍니다.

## Voice & Content Strategy

- 말투는 합니다체로 통일합니다. 버튼은 '저장하기'처럼 동작으로 적습니다.
- 오류는 '무엇이 안 됐는지 + 어떻게 하면 되는지' 순서로 적고 사용자를 탓하지 않습니다.
- 금액 12,000원, 날짜 2026년 12월 26일(토), 시간 오후 3:20 형식으로 통일합니다.
- 이름 뒤 조사가 어색해지지 않게 '님'을 붙이거나 문장을 바꿉니다.

## Components

값은 맨 위 `components` 토큰에 있습니다. 토큰으로 적을 수 없는 규칙만 여기에 둡니다.

- 테두리 대신 면과 여백으로 나눕니다. 선택지, 카드, 보조 버튼은 `muted` 면으로 채우고 테두리를 두지 않습니다.
- 테두리는 글을 쓰는 입력칸(`border-strong`)과 지금 고른 항목(`primary` 2px)에만 씁니다.
- 면 위에 면을 겹치면 색을 한 단계 바꿉니다. 같은 색 카드 안에 같은 색 버튼을 넣지 않습니다.
- 초점은 3px `ring` 테두리를 2px 띄워 그립니다. 지우지 않습니다.
- 오류 입력칸은 `error` 테두리, 아이콘, 아래쪽 설명을 함께 씁니다.
- 처리 중 버튼은 폭을 유지한 채 잠그고 '저장 중'처럼 글자를 바꿉니다.
- 아이콘은 한 세트만 쓰고 이모지로 대신하지 않습니다.

## Do's and Don'ts

- 할 것: 마감된 시간은 숨기지 말고 '마감'으로 보여 줍니다.
- 하지 말 것: 방금 찬 시간을 고른 사람을 처음 단계로 돌려보내지 않습니다.
- 이 업종에서 피할 것: Outdated interface + Confusing booking + AI purple/pink gradients

## Screens

### 예약 (`booking`)

- 영역 순서: service or person → date → time slots → contact → confirmation
- 부품: calendar, time slot button, summary card, primary button
- 꼭 그릴 상태: fully booked, slot just taken, held, confirmed, cancelled
- 할 것: 마감된 시간은 숨기지 말고 '마감'으로 보여 줍니다.
- 할 것: 날짜는 12월 26일(토)처럼 요일까지 적습니다.
- 할 것: 취소·변경 기한을 확정 전에 알립니다.
- 하지 말 것: 방금 찬 시간을 고른 사람을 처음 단계로 돌려보내지 않습니다.

## States

- **loading**: 1초 안에 끝나면 표시하지 않고, 넘으면 실제 배치와 같은 뼈대를 보여 줍니다.
- **empty**: 왜 비었는지와 지금 할 수 있는 행동 하나를 줍니다.
- **error**: 무엇이 안 됐는지, 입력은 남아 있는지, 다음에 할 일을 적습니다.
- **offline**: 마지막으로 받은 내용을 남기고 언제 기준인지 적습니다.
- **no permission**: 막힌 이유와 누구에게 요청할지 알려 줍니다.
- **success**: 바뀐 결과를 그 자리에서 보여 주고, 되돌릴 수 있으면 되돌리기를 붙입니다.
