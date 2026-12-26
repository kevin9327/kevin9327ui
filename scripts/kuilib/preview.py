"""Self-contained preview.html: palette, type, controls, states and one sketch per screen layout."""
from html import escape as h

from .designmd import tokens_css
from .sketches import SPECIAL, kiosk_checkout, kiosk_error

CSS = """
*{box-sizing:border-box}body{margin:0}main{max-width:1240px;margin:0 auto;padding:32px 24px 80px}
h1,h2,h3,p{margin:0}.t-display{font:var(--weight-display) var(--text-display)/var(--leading-display) var(--font-display);letter-spacing:var(--tracking-display,0)}
.t-h2{font:var(--weight-h2) var(--text-h2)/var(--leading-h2) var(--font-h2);letter-spacing:var(--tracking-h2,0)}
.t-h3{font:var(--weight-h3) var(--text-h3)/var(--leading-h3) var(--font-h3)}
.t-sm{font-size:var(--text-body-sm);line-height:var(--leading-body-sm)}.t-cap{font-size:var(--text-caption);line-height:var(--leading-caption)}
.dim{color:var(--color-muted-foreground)}.top{display:flex;justify-content:space-between;align-items:flex-start;gap:24px;margin-bottom:40px}
.block{margin-top:56px}.block>.t-h2{margin-bottom:16px}.row{display:flex;flex-wrap:wrap;gap:var(--space-sm);align-items:center}
.sw{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}.sw div{border-radius:var(--radius-md);padding:12px;min-height:76px;border:1px solid var(--color-border);display:flex;flex-direction:column;justify-content:space-between;font:500 13px/1.4 var(--font-body)}
.btn{font:600 var(--text-label)/1.2 var(--font-body);border-radius:var(--radius-md);border:1px solid transparent;padding:VAR_PAD;min-height:VAR_H;cursor:pointer;transition:background var(--motion-fast),transform var(--motion-fast);white-space:nowrap}
.btn:active{transform:scale(.98)}.p{background:var(--color-primary);color:var(--color-on-primary)}.p:hover{background:var(--color-primary-hover)}.p:active{background:var(--color-primary-pressed)}
.s{background:var(--fill-control);color:var(--color-foreground);border-color:var(--line-control)}.card .s{background:var(--fill-nested)}.s:hover,.card .s:hover{background:var(--color-primary-soft)}
.d{background:var(--color-error);color:var(--color-on-error)}.btn:disabled{background:var(--color-disabled);color:var(--color-on-disabled);cursor:not-allowed}
.badge.none{background:var(--color-muted);color:var(--color-muted-foreground)}.badge{font:600 var(--text-caption)/1.5 var(--font-body);padding:2px 10px;border-radius:999px;white-space:nowrap}
.success{background:var(--color-success-soft);color:var(--color-on-success-soft)}.warning{background:var(--color-warning-soft);color:var(--color-on-warning-soft)}
.error{background:var(--color-error-soft);color:var(--color-on-error-soft)}.info{background:var(--color-info-soft);color:var(--color-on-info-soft)}
.card{background:var(--fill-card);border:1px solid var(--line-card);border-radius:var(--radius-lg);padding:var(--space-lg)}
.feel{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:32px 56px;align-items:end;padding:clamp(28px,5vw,56px);border-radius:calc(var(--radius-lg)*1.2);background:var(--color-primary);color:var(--color-on-primary);margin-bottom:24px}.feel p{max-width:34em}.feel .t-display{text-wrap:balance}.feel p+p{margin-top:16px}
.earliest{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:16px 18px;border-radius:var(--radius-lg);background:var(--color-primary-soft);color:var(--color-on-primary-soft)}
label{display:block;font:600 var(--text-body-sm)/1.4 var(--font-body);margin-bottom:6px}
input,select{width:100%;font:400 var(--text-body)/1.4 var(--font-body);min-height:VAR_H;padding:0 14px;border-radius:var(--radius-md);border:1px solid var(--color-border-strong);background:var(--color-surface);color:var(--color-foreground)}
input.bad{border:2px solid var(--color-error)}.msg{color:var(--color-on-error-soft);font-size:var(--text-body-sm);margin-top:6px}
.frame{border:1px solid var(--color-border);border-radius:var(--radius-lg);overflow:hidden;background:var(--color-background)}
.app{display:grid;grid-template-columns:200px 1fr;min-height:420px}.side{background:var(--color-surface);border-right:1px solid var(--color-border);padding:16px 12px}
.side a{display:block;padding:9px 12px;border-radius:var(--radius-md);color:var(--color-muted-foreground);text-decoration:none;font-size:var(--text-body-sm);margin-bottom:2px}.side a.on{background:var(--color-muted);color:var(--color-foreground);font-weight:600}
.work{padding:20px;min-width:0}.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px;margin:16px 0}.kpis .card,.tight{padding:14px}
.num{font:600 calc(var(--text-h2)*1)/1.2 var(--font-body);font-variant-numeric:tabular-nums}
table{width:100%;border-collapse:collapse;font-size:var(--text-body-sm)}th{font:600 var(--text-caption)/1.5 var(--font-body);text-align:left;background:var(--color-muted);color:var(--color-muted-foreground)}th,td{padding:9px 12px;border-bottom:1px solid var(--color-border)}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.phone{width:360px;max-width:100%;height:640px;display:flex;flex-direction:column;border-radius:28px}.scroll{flex:1;overflow:auto;padding:16px;display:grid;gap:12px;align-content:start}
.tabs{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--color-border);background:var(--color-surface)}.tabs span{padding:12px 0 14px;text-align:center;font-size:12px;color:var(--color-muted-foreground)}.tabs .on{color:var(--color-link);font-weight:700}
.bub{max-width:75%;padding:10px 14px;border-radius:var(--radius-lg);background:var(--fill-card);border:1px solid var(--line-card);justify-self:start}.bub.me{justify-self:end;background:var(--color-primary);color:var(--color-on-primary);border:0}
.kiosk{width:540px;max-width:100%;aspect-ratio:9/16;overflow:hidden}.kiosk>div{width:1080px;height:1920px;transform:scale(.5);transform-origin:0 0;display:flex;flex-direction:column;padding:96px 72px;gap:56px}
.kiosk p:not([class]){font-size:var(--text-body-lg)}.choices{display:grid;grid-template-columns:1fr 1fr;gap:32px;flex:1;grid-auto-rows:1fr;max-height:1100px;margin-top:auto}.choice{min-height:280px;border-radius:var(--radius-lg);border:3px solid var(--line-control);background:var(--fill-control);color:inherit;font:var(--weight-h1) var(--text-h1)/1.3 var(--font-heading);padding:40px;display:flex;align-items:flex-end;text-align:left;cursor:pointer}.choice.on{background:var(--color-primary);color:var(--color-on-primary);border-color:var(--color-primary)}
.kiosk .foot{display:grid;grid-template-columns:1fr 2fr;gap:24px}.bar{height:16px;border-radius:99px;background:var(--color-muted);overflow:hidden}.bar i{display:block;height:100%;width:33%;background:var(--color-primary)}
.land{padding:clamp(32px,6vw,80px) clamp(20px,5vw,64px);display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:40px;align-items:center}.ph{min-height:260px;border-radius:var(--radius-lg);background:var(--color-primary-soft);display:grid;place-items:center;color:var(--color-on-primary-soft);padding:20px;text-align:center}
.map{display:grid;grid-template-columns:minmax(200px,300px) 1fr;min-height:400px}.sk{height:14px;border-radius:6px;background:var(--color-muted);margin:10px 0}.card .sk{background:var(--color-border)}
.form{max-width:640px;margin:0 auto;padding:32px 24px;display:grid;gap:18px}.wrap{overflow-x:auto}
@media(max-width:720px){.app,.map{grid-template-columns:1fr}.side{display:none}.top{flex-direction:column}}
"""


def _chart():
    pts = "0,92 60,80 120,84 180,58 240,64 300,40 360,46 420,24"
    return (f'<svg viewBox="0 0 420 110" preserveAspectRatio="none" style="display:block;width:100%;height:150px" aria-hidden="true"><polyline points="{pts}" fill="none" '
            'stroke="var(--color-primary)" stroke-width="2.5" stroke-linejoin="round" vector-effect="non-scaling-stroke"/><line x1="0" y1="108" x2="420" y2="108" stroke="var(--color-border-strong)"/></svg>')


def _sketch(screen, d):
    ko = d["korean"]
    L = lambda a, b: a if ko else b
    title = h(screen["ko"] if ko else screen["en"])
    table = "".join(f'<tr><td>{L("항목", "Item")} {n}</td><td><span class="badge {k}">{s}</span></td><td class="n">{v}</td></tr>' for n, k, s, v in (
        ("A-104", "success", L("정상", "OK"), "1,284"), ("A-105", "warning", L("확인 필요", "Check"), "972"), ("A-106", "error", L("실패", "Failed"), "0")))
    head = f'<tr><th>{L("이름", "Name")}</th><th>{L("상태", "Status")}</th><th class="n">{L("수량", "Count")}</th></tr>'
    search = f'<div class="row" style="margin:14px 0"><input style="flex:1;min-width:160px" aria-label="{L("검색", "Search")}" placeholder="{L("이름으로 검색", "Search by name")}"><button class="btn s">{L("필터", "Filter")}</button></div>'
    nav = "".join(f'<a class="{"on" if i == 0 else ""}" href="#">{x}</a>' for i, x in enumerate(L(["현황", "목록", "일정", "설정"], ["Overview", "Records", "Schedule", "Settings"])))
    kind = "kiosk" if d["device"] == "kiosk" else screen["shell"]
    if kind == "kiosk":
        if screen["id"] == "checkout":
            body = kiosk_checkout(L)
        elif screen["id"] == "error-page":
            body = kiosk_error(L)
        elif screen["id"] == "kiosk-idle":
            body = f'<p class="t-display" style="margin-top:auto">{L("화면을 누르면<br>시작합니다", "Touch the screen<br>to start")}</p><div class="foot" style="margin-top:auto"><button class="btn s">{L("큰 글씨", "Large text")}</button><button class="btn p">{L("시작하기", "Start")}</button></div>'
        elif screen["id"] in ("kiosk-measure", "report"):
            done = screen["id"] == "report"
            body = (f'<p class="t-display">{L("결과가 나왔어요", "Your result is ready") if done else L("측정하고 있어요", "Measuring now")}</p><p>{L("정상 범위와 함께 확인해 주세요.", "Shown with the normal range.") if done else L("발판 위에서 움직이지 말고 기다려 주세요.", "Stand still on the plate.")}</p>'
                    f'<div class="ph" style="flex:1">{L("결과 그래프 자리", "Result chart") if done else L("자세 안내 그림 자리", "Posture illustration")}</div>' + ("" if done else f'<div class="bar"><i></i></div><p>{L("20초 남았어요", "20 seconds left")}</p>')
                    + f'<div class="foot"><button class="btn s">{L("처음으로", "Home") if done else L("그만하기", "Stop")}</button><button class="btn p">{L("인쇄하기", "Print") if done else L("도움 요청", "Get help")}</button></div>')
        else:
            names = L(["처음 왔어요", "예약했어요", "결과를 볼래요", "직원을 부를래요"], ["First visit", "I have a booking", "See my result", "Call staff"])
            body = f'<div class="bar"><i></i></div><p class="t-display">{L("무엇을<br>도와드릴까요?", "How can<br>we help?")}</p><div class="choices">' + "".join(f'<button class="choice {"on" if i == 1 else ""}">{x}</button>' for i, x in enumerate(names)) + f'</div><div class="foot"><button class="btn s">{L("이전", "Back")}</button><button class="btn p">{L("다음", "Next")}</button></div>'
        return title, f'<div class="frame kiosk"><div>{body}</div></div>'
    if screen["id"] in SPECIAL:
        return title, SPECIAL[screen["id"]](L)
    if kind == "app":
        cards = "".join(f'<div class="card"><p class="t-cap dim">{a}</p><p class="num">{b}</p><p class="t-cap dim">{c}</p></div>' for a, b, c in (
            L([("오늘 처리", "1,284", "어제보다 32 많음"), ("확인 필요", "17", "목표 10 이하"), ("평균 시간", "4.2초", "09:20 기준")],
              [("Processed today", "1,284", "32 more than yesterday"), ("Needs review", "17", "Target 10 or fewer"), ("Average time", "4.2s", "As of 09:20")])))
        return title, f'<div class="frame app"><nav class="side">{nav}</nav><div class="work"><div class="row" style="justify-content:space-between"><h3 class="t-h3">{title}</h3><button class="btn p">{L("내보내기", "Export")}</button></div><div class="kpis">{cards}</div><div class="card tight">{_chart()}</div><div class="wrap" style="margin-top:12px"><table>{head}{table}</table></div></div></div>'
    if kind == "table":
        return title, f'<div class="frame"><div class="work"><div class="row" style="justify-content:space-between"><h3 class="t-h3">{title}</h3><button class="btn p">{L("추가하기", "Add")}</button></div>{search}<div class="wrap"><table>{head}{table}</table></div></div></div>'
    if kind == "form":
        return title, f'<div class="frame"><form class="form" onsubmit="return false"><h3 class="t-h2">{title}</h3><div><label for="a-{screen["id"]}">{L("이름", "Name")}</label><input id="a-{screen["id"]}" value="{L("홍길동", "Alex Kim")}"></div><div><label for="b-{screen["id"]}">{L("휴대폰 번호", "Phone number")}</label><input id="b-{screen["id"]}" class="bad" aria-invalid="true" value="010-12"><p class="msg">{L("번호가 짧아요. 11자리로 적어 주세요.", "This number is too short. Enter all 11 digits.")}</p></div><button class="btn p">{L("다음으로", "Continue")}</button></form></div>'
    if kind in ("mobile", "chat"):
        if kind == "chat":
            inner = "".join(f'<div class="bub {c}">{x}</div>' for c, x in L([("", "안녕하세요, 내일 시간 괜찮으세요?"), ("me", "네, 오후 3시 좋아요."), ("", "그럼 그때 뵐게요.")], [("", "Hi, are you free tomorrow?"), ("me", "Yes, 3 pm works."), ("", "See you then.")]))
            foot = f'<div class="row" style="padding:12px;flex-wrap:nowrap"><input aria-label="{L("메시지", "Message")}" placeholder="{L("메시지 입력", "Write a message")}"><button class="btn p">{L("보내기", "Send")}</button></div>'
        else:
            inner = f'<h3 class="t-h2">{title}</h3><div class="card"><p class="t-h3">{L("오늘 할 일 하나", "One thing for today")}</p><p class="t-sm dim" style="margin:6px 0 14px">{L("가장 중요한 다음 행동을 맨 위에 둡니다.", "The most important next action goes first.")}</p><button class="btn p" style="width:100%">{L("시작하기", "Start")}</button></div>' + "".join(f'<div class="card tight"><div class="row" style="justify-content:space-between"><b>{x}</b><span class="badge {k}">{s}</span></div></div>' for x, k, s in L([("첫 번째 항목", "info", "새로움"), ("두 번째 항목", "success", "완료")], [("First item", "info", "New"), ("Second item", "success", "Done")]))
            foot = '<div class="tabs">' + "".join(f'<span class="{"on" if i == 0 else ""}">{x}</span>' for i, x in enumerate(L(["홈", "찾기", "알림", "내 정보"], ["Home", "Search", "Alerts", "Me"]))) + "</div>"
        return title, f'<div class="frame phone"><div class="scroll">{inner}</div>{foot}</div>'
    if kind == "map":
        items = "".join(f'<div class="card tight" style="margin-bottom:8px"><b>{x}</b><p class="t-sm dim">{y}</p></div>' for x, y in L([("1호점", "350m, 영업 중"), ("2호점", "1.2km, 곧 마감")], [("Store 1", "350 m, open"), ("Store 2", "1.2 km, closing soon")]))
        return title, f'<div class="frame map"><div class="work">{search}{items}</div><div class="ph" style="border-radius:0">{L("지도 자리", "Map area")}</div></div>'
    return title, f'<div class="frame land"><div><h3 class="t-display">{L("무엇을 해 주는지<br>한 문장으로", "Say what it does<br>in one line")}</h3><p class="dim" style="margin:16px 0 24px">{L("누구에게 왜 좋은지 두 줄 안에 적습니다.", "Who it is for and why, in two lines.")}</p><button class="btn p">{L("시작하기", "Get started")}</button></div><div class="ph">{L("실제 화면이나 사진 자리", "Real screenshot or photo")}</div></div>'


def html(d):
    ko = d["korean"]
    L = lambda a, b: a if ko else b
    col = d["tokens"]["colors"]
    button = d["tokens"]["components"]["button-primary"]
    css = CSS.replace("VAR_PAD", button["padding"]).replace("VAR_H", button["height"])
    pairs = (("background", "foreground"), ("surface", "muted-foreground"), ("primary", "on-primary"), ("secondary", "on-secondary"), ("accent", "on-accent"),
             ("muted", "muted-foreground"), ("success", "on-success"), ("warning", "on-warning"), ("error", "on-error"), ("info", "on-info"))
    swatches = "".join(f'<div style="background:var(--color-{b});color:var(--color-{f})"><span>{b}</span><span>{col[b]}</span></div>' for b, f in pairs)
    sketches = []
    m, i = d["direction"], 0 if ko else 1
    feel = (f'<section class="feel"><p class="t-display">{h(m["tone"][i])}</p><div><p><b>{L("기억에 남을 한 가지", "The one memorable thing")}</b><br>{h(m["signature"][i])}</p>'
            f'<p><b>{L("그림", "Imagery")}</b><br>{h(m["imagery"][i])}</p></div></section>')
    for screen in d["screens"]:
        title, body = _sketch(screen, d)
        sketches.append(f'<section class="block"><h2 class="t-h2">{title}</h2>{body}</section>')
    scale = "".join(f'<p style="font:var(--weight-{n}) min(var(--text-{n}),9vw)/var(--leading-{n}) var(--font-{n if n[0] in "dh" else "body"});letter-spacing:var(--tracking-{n},0);margin-top:12px">{n} {L("다람쥐 헌 쳇바퀴에 타고파 0123", "Sphinx of black quartz 0123")}</p>' for n in ("display", "h1", "h2", "h3", "body-lg", "body", "body-sm", "caption"))
    other = "light" if d["dark"] else "dark"
    return f"""<!doctype html>
<html lang="{'ko' if ko else 'en'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{h(d['name'])}</title>
<style>{tokens_css(d)}{css}</style></head><body><main>
<div class="top"><div><h1 class="t-h2">{h(d['name'])}</h1><p class="dim" style="margin-top:8px">{h(d['product']['name'])} / {h(m['ko'] if ko else m['en'])}. {L('숫자와 이름은 모두 예시입니다.', 'All names and figures are samples.')}</p></div>
<button class="btn s" onclick="document.documentElement.toggleAttribute('data-theme')||0;var r=document.documentElement;r.hasAttribute('data-theme')&&r.setAttribute('data-theme','{other}')">{L('밝게 / 어둡게', 'Light / dark')}</button></div>
{feel}<div class="sw">{swatches}</div>
<section class="block"><h2 class="t-h2">{L('글자', 'Type')}</h2>{scale}</section>
<section class="block"><h2 class="t-h2">{L('버튼과 상태', 'Controls and states')}</h2><div class="row"><button class="btn p">{L('저장하기', 'Save')}</button><button class="btn s">{L('취소', 'Cancel')}</button><button class="btn d">{L('삭제하기', 'Delete')}</button><button class="btn" disabled>{L('저장 중', 'Saving')}</button><span class="badge success">{L('완료', 'Done')}</span><span class="badge warning">{L('주의', 'Warning')}</span><span class="badge error">{L('실패', 'Failed')}</span><span class="badge info">{L('안내', 'Info')}</span></div>
<div class="kpis" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))"><div class="card"><p class="t-cap dim">{L('불러오는 중', 'Loading')}</p><div class="sk"></div><div class="sk" style="width:70%"></div><div class="sk" style="width:45%"></div></div>
<div class="card"><p class="t-h3">{L('아직 등록한 항목이 없어요', 'Nothing here yet')}</p><p class="t-sm dim" style="margin:6px 0 12px">{L('첫 항목을 추가하면 여기에 보여요.', 'Your first item will appear here.')}</p><button class="btn s">{L('추가하기', 'Add item')}</button></div>
<div class="card"><p class="t-h3">{L('불러오지 못했어요', 'Could not load')}</p><p class="t-sm dim" style="margin:6px 0 12px">{L('인터넷 연결을 확인하고 다시 시도해 주세요.', 'Check your connection and try again.')}</p><button class="btn s">{L('다시 시도', 'Try again')}</button></div></div></section>
{''.join(sketches)}</main></body></html>
"""
