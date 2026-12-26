# kevin9327ui

"병원 예약 앱"처럼 한 문장으로 요청하면, AI 에이전트가 화면을 만들 때 그대로 따를 디자인 규칙을 만들어 주는 스킬입니다. 한국어와 영어를 알아듣고, Claude Code와 Codex에서 씁니다.

*A UI design skill for coding agents that understands Korean and English: one sentence in, `DESIGN.md`, `tokens.css` and a preview out.*

[![병원 예약 화면 세 장. 진료 고르기, 어두운 화면에서 날짜와 시간 고르기, 예약 완료. 숲속 병원 앞에 곰과 토끼 선생님이 서 있습니다](docs/clinic-booking.png)](https://kevin9327.github.io/kevin9327ui/examples/clinic-booking/)

**[이 화면 직접 눌러 보기](https://kevin9327.github.io/kevin9327ui/examples/clinic-booking/)**

위 화면은 "동네 소아과 진료 예약 모바일 화면"이라는 요청으로 [디자인 규칙](examples/clinic-booking/DESIGN.md)을 만들고, 에이전트가 그 규칙대로 끝까지 만든 결과입니다. 병원 이름 "새싹숲"을 숲으로 그렸고, 고른 시간에 맞춰 해가 움직입니다. 예약, 변경, 취소가 모두 동작합니다. 불러오는 중, 마감, 방금 다른 사람이 잡은 시간, 연결 실패 같은 상태도 화면 맨 아래 "다른 상태 보기"에서 볼 수 있습니다. 병원은 가상이고, 입력한 내용은 전송하거나 저장하지 않습니다.

## 시작하기

Python 3.9 이상만 있으면 됩니다. 따로 설치할 패키지는 없습니다.

```
git clone https://github.com/kevin9327/kevin9327ui
python kevin9327ui/scripts/attach.py
```

`attach.py`는 이 폴더를 Claude Code(`~/.claude/skills`)와 Codex(`~/.agents/skills`)에 연결합니다. 그다음부터는 에이전트에게 평소처럼 말하면 됩니다.

> 병원 예약 앱 화면 만들어줘

연결을 떼려면 `--remove`를 붙입니다. 다른 도구에서는 프로젝트의 `AGENTS.md`에 이 폴더의 `SKILL.md`를 읽으라고 한 줄 적으면 됩니다.

## 만들어지는 파일

| 파일 | 내용 |
|---|---|
| `DESIGN.md` | 색, 글꼴, 간격, 부품, 화면별 구성과 상태 |
| `design/tokens.css` | 위 값을 코드에서 바로 쓰는 변수. 밝은 화면과 어두운 화면 |
| `design/preview.html` | 만들기 전에 눈으로 보는 미리보기 |

## 들어 있는 것

- **분위기 10가지:** 그림책, 동네 가게, 관제실, 잡지 등. 제품에 맞는 하나를 골라 기억에 남을 요소, 그림, 피할 것을 정합니다. `--look`으로 바꿀 수 있습니다.
- **앱 화면 규격 35종:** 대시보드, 목록, 예약, 결제, 채팅, 키오스크 등. 화면마다 순서, 부품, 꼭 있어야 할 상태를 정해 두었습니다.
- **한국어 사전:** 제품 유형 194개와 "깔끔하게", "네온 느낌" 같은 분위기 표현을 알아듣습니다.
- **한글 규칙:** 단어 중간에서 끊기지 않는 줄바꿈, 자간, 말투, 한글 글꼴 조합 16개.
- **자동 검사:** 글자와 배경의 대비가 4.5:1에 못 미치면 색을 고치고, 빠진 상태와 잘못된 참조를 찾습니다.
- **[ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 자료:** 색 조합 194개, UX 지침 141개, 개발 기술 23종의 지침, 로고와 배너와 발표 자료용 스킬 6종, 완성 화면 예시와 디자인 검토 절차.

## 직접 쓰는 명령

```
python scripts/kui.py design "설비 모니터링 대시보드" --primary "#0F766E" --out .
python scripts/kui.py find "입력 폼 오류 메시지"
python scripts/kui.py find "목록 성능" --stack react
python scripts/kui.py screen booking
python scripts/kui.py check DESIGN.md
```

고친 뒤에는 `python -m unittest discover -s tests`로 시험합니다.

## 라이선스

[MIT](LICENSE)입니다. 함께 담은 자료의 출처와 조건은 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)에 있습니다.
