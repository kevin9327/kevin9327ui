"""Layout sketches for screens whose shape differs from their shell's default."""


def _items(rows, inner):
    return "".join(inner(*r) for r in rows)


def monitoring(L):
    tiles = _items(L([("1호기", "success", "가동 중", "09:20"), ("2호기", "success", "가동 중", "09:20"), ("3호기", "error", "정지", "09:12"), ("4호기", "warning", "온도 높음", "09:19"), ("5호기", "success", "가동 중", "09:20"), ("6호기", "", "연결 끊김", "08:55")],
                      [("Line 1", "success", "Running", "09:20"), ("Line 2", "success", "Running", "09:20"), ("Line 3", "error", "Stopped", "09:12"), ("Line 4", "warning", "Hot", "09:19"), ("Line 5", "success", "Running", "09:20"), ("Line 6", "", "Offline", "08:55")]),
                   lambda n, k, s, t: f'<div class="card tight" style="{"" if k else "opacity:.75"}"><div class="row" style="justify-content:space-between"><b>{n}</b><span class="badge {k or "none"}">{s}</span></div><p class="t-cap dim" style="margin-top:8px">{L("마지막 수신", "Last seen")} {t}</p></div>')
    log = _items(L([("09:12", "3호기 정지", "확인 전"), ("09:05", "4호기 온도 82도", "김OO 확인")], [("09:12", "Line 3 stopped", "Not acknowledged"), ("09:05", "Line 4 at 82 C", "Acknowledged by Kim")]),
                 lambda t, a, b: f'<tr><td class="tabular">{t}</td><td>{a}</td><td>{b}</td></tr>')
    return (f'<div class="frame"><div class="row error" style="padding:12px 20px;justify-content:space-between"><b>{L("3호기가 멈췄어요. 8분째입니다.", "Line 3 has been stopped for 8 minutes.")}</b><button class="btn d">{L("확인 처리", "Acknowledge")}</button></div>'
            f'<div class="work"><div class="kpis" style="margin-top:0;grid-template-columns:repeat(auto-fill,minmax(190px,1fr))">{tiles}</div><div class="wrap"><table>{log}</table></div></div></div>')


def detail(L):
    facts = _items(L([("담당", "김OO"), ("등록일", "2026년 12월 26일(토)"), ("위치", "2층 A구역")], [("Owner", "Alex Kim"), ("Created", "Sat, Dec 26, 2026"), ("Location", "Floor 2, Zone A")]),
                   lambda a, b: f'<div style="display:grid;grid-template-columns:110px 1fr;padding:10px 0;border-bottom:1px solid var(--color-border)"><span class="dim">{a}</span><span>{b}</span></div>')
    return f'<div class="frame"><div class="work"><p class="t-sm"><a href="#" style="color:var(--color-link)">{L("목록으로", "Back to list")}</a></p><div class="row" style="justify-content:space-between;margin:8px 0 16px"><div class="row"><h3 class="t-h2">A-104</h3><span class="badge warning">{L("확인 필요", "Needs review")}</span></div><div class="row"><button class="btn s">{L("고치기", "Edit")}</button><button class="btn p">{L("확인 완료", "Mark reviewed")}</button></div></div><div class="kpis" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))"><div class="card">{facts}</div><div class="ph" style="min-height:180px">{L("사진 자리", "Photo")}</div></div></div></div>'


def calendar(L):
    days = "".join(f'<div class="t-cap dim" style="padding:6px 8px;border-right:1px solid var(--color-border);border-bottom:1px solid var(--color-border)">{x}</div>' for x in L("월화수목금토일", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]))
    cells = "".join(f'<div style="min-height:64px;padding:6px 8px;border-right:1px solid var(--color-border);border-bottom:1px solid var(--color-border)"><span class="t-cap tabular" style="{"display:inline-grid;place-items:center;min-width:26px;height:26px;border-radius:99px;background:var(--color-primary);color:var(--color-on-primary)" if n == 17 else ""}">{n}</span>{f"<div class=badge style=margin-top:4px;background:var(--color-muted)>{L("회의 10:00", "Meeting 10:00")}</div>" if n in (9, 17) else ""}</div>' for n in range(1, 29))
    return f'<div class="frame"><div class="work"><div class="row" style="justify-content:space-between;margin-bottom:12px"><h3 class="t-h3">{L("2027년 2월", "February 2027")}</h3><div class="row"><button class="btn s">{L("오늘", "Today")}</button><button class="btn p">{L("일정 추가", "Add event")}</button></div></div><div class="wrap"><div style="display:grid;grid-template-columns:repeat(7,minmax(96px,1fr));border-top:1px solid var(--color-border);border-left:1px solid var(--color-border)">{days}{cells}</div></div></div></div>'


def editor(L):
    tools = "".join(f'<button class="btn s">{x}</button>' for x in L(["되돌리기", "굵게", "제목", "이미지"], ["Undo", "Bold", "Heading", "Image"]))
    return f'<div class="frame"><div class="row" style="justify-content:space-between;padding:12px 16px;border-bottom:1px solid var(--color-border);background:var(--color-surface)"><div class="row">{tools}</div><span class="t-sm dim">{L("방금 저장됨", "Saved just now")}</span></div><div style="display:grid;grid-template-columns:1fr 220px"><div style="padding:32px"><h3 class="t-h2">{L("제목 없는 문서", "Untitled")}</h3><p style="margin-top:12px;max-width:60ch">{L("여기에 내용을 적습니다.", "Write here.")}</p></div><div class="side" style="border-right:0;border-left:1px solid var(--color-border);display:block"><label>{L("글자 크기", "Text size")}</label><select><option>16</option></select></div></div></div>'


def docs(L):
    nav = "".join(f'<a class="{"on" if i == 1 else ""}" href="#">{x}</a>' for i, x in enumerate(L(["처음 시작", "설치하기", "자주 묻는 질문"], ["Get started", "Install", "FAQ"])))
    return f'<div class="frame app" style="min-height:300px"><nav class="side">{nav}</nav><div class="work"><input aria-label="{L("검색", "Search")}" placeholder="{L("무엇을 찾으세요?", "What are you looking for?")}"><h3 class="t-h2" style="margin:20px 0 8px">{L("설치하기", "Install")}</h3><p>{L("아래 명령을 한 번만 실행합니다.", "Run this command once.")}</p><div class="row" style="margin-top:12px;justify-content:space-between;background:var(--color-muted);border-radius:var(--radius-md);padding:10px 14px"><code style="font-family:var(--font-mono)">npm install example</code><button class="btn s">{L("복사", "Copy")}</button></div></div></div>'


def catalog(L):
    cards = _items(L([("면 티셔츠", "12,000원", "", ""), ("린넨 셔츠", "39,000원", "49,000원", ""), ("울 머플러", "28,000원", "", "품절")], [("Cotton tee", "$12", "", ""), ("Linen shirt", "$39", "$49", ""), ("Wool scarf", "$28", "", "Sold out")]),
                   lambda n, p, o, s: f'<div><div class="ph" style="aspect-ratio:1;min-height:0">{s or L("상품 사진", "Photo")}</div><p style="margin-top:10px">{n}</p><p><b class="tabular">{p}</b> <s class="dim t-sm">{o}</s></p></div>')
    chips = "".join(f'<button class="btn s">{x}</button>' for x in L(["사이즈", "색상", "가격"], ["Size", "Colour", "Price"]))
    return f'<div class="frame"><div class="work"><div class="row" style="justify-content:space-between"><h3 class="t-h3">{L("상의 128개", "Tops, 128 items")}</h3><div class="row">{chips}</div></div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:20px;margin-top:20px">{cards}</div></div></div>'


def _money(L, button):
    rows = _items(L([("상품", "51,000원"), ("배송비", "3,000원")], [("Items", "$51"), ("Delivery", "$3")]), lambda a, b: f'<div class="row" style="justify-content:space-between;padding:6px 0"><span class="dim">{a}</span><span class="tabular">{b}</span></div>')
    return f'<div class="card">{rows}<div class="row" style="justify-content:space-between;border-top:1px solid var(--color-border);margin-top:8px;padding-top:12px"><b>{L("모두", "Total")}</b><b class="num">{L("54,000원", "$54")}</b></div><button class="btn p" style="width:100%;margin-top:16px">{button}</button></div>'


def cart(L):
    lines = _items(L([("면 티셔츠", "흰색 / M"), ("린넨 셔츠", "남색 / L")], [("Cotton tee", "White / M"), ("Linen shirt", "Navy / L")]), lambda a, b: f'<div class="card tight row" style="justify-content:space-between;margin-bottom:10px"><div><b>{a}</b><p class="t-sm dim">{b}</p></div><div class="row"><button class="btn s" aria-label="{L("줄이기", "Less")}">-</button><span class="tabular">1</span><button class="btn s" aria-label="{L("늘리기", "More")}">+</button></div></div>')
    return f'<div class="frame"><div class="work" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px"><div>{lines}</div>{_money(L, L("주문하기", "Go to checkout"))}</div></div>'


def checkout(L):
    ways = "".join(f'<label style="display:flex;gap:10px;align-items:center;margin:0;padding:14px;border:{"2px solid var(--color-primary)" if i == 0 else "1px solid var(--color-border-strong)"};border-radius:var(--radius-md)"><input type="radio" name="pay" {"checked" if i == 0 else ""} style="width:20px;min-height:20px;margin:0;accent-color:var(--color-primary)">{x}</label>' for i, x in enumerate(L(["카드", "계좌이체", "간편결제"], ["Card", "Bank transfer", "Wallet"])))
    return f'<div class="frame"><div class="work" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px"><div style="display:grid;gap:10px;align-content:start"><h3 class="t-h3">{L("결제 방법", "Payment method")}</h3>{ways}</div>{_money(L, L("54,000원 결제하기", "Pay $54"))}</div></div>'


def booking(L):
    slots = "".join(f'<button class="btn {"p" if i == 2 else "s"}" {"disabled" if x[1] else ""}>{x[0]}{x[1]}</button>' for i, x in enumerate(L([("오전 9:30", ""), ("오전 10:00", " 마감"), ("오전 11:00", ""), ("오후 2:00", ""), ("오후 3:30", "")], [("9:30", ""), ("10:00", " Full"), ("11:00", ""), ("14:00", ""), ("15:30", "")])))
    days = "".join(f'<button class="btn {"p" if i == 1 else "s"}">{x}</button>' for i, x in enumerate(L(["28일(월)", "29일(화)", "30일(수)", "31일(목)"], ["Mon 28", "Tue 29", "Wed 30", "Thu 31"])))
    return f'<div class="frame"><div class="form"><h3 class="t-h2">{L("언제 오실래요?", "When works for you?")}</h3><div class="earliest"><div><p class="t-sm">{L("가장 빠른 시간", "Earliest time")}</p><p class="t-h3">{L("오늘 오후 4:30", "Today, 16:30")}</p></div><button class="btn p">{L("고르기", "Choose")}</button></div><div class="row">{days}</div><div class="row">{slots}</div><div class="card tight"><b>{L("12월 29일(화) 오전 11:00", "Tue, Dec 29, 11:00")}</b><p class="t-sm dim">{L("하루 전까지 바꾸거나 취소할 수 있어요.", "Change or cancel up to a day before.")}</p></div><button class="btn p">{L("예약하기", "Book")}</button></div></div>'


def settings(L):
    rows = _items(L([("예약 알림", "하루 전에 알려 드려요.", True), ("광고 알림", "할인 소식을 보내 드려요.", False)], [("Booking reminders", "We remind you a day before.", True), ("Offers", "We send you discounts.", False)]), lambda a, b, on: f'<div class="row" style="justify-content:space-between;padding:14px 0;border-bottom:1px solid var(--color-border)"><div><b>{a}</b><p class="t-sm dim">{b}</p></div><span role="switch" aria-checked="{str(on).lower()}" aria-label="{a}" tabindex="0" style="width:52px;height:30px;border-radius:99px;padding:3px;display:flex;justify-content:{"flex-end" if on else "flex-start"};background:var({"--color-primary" if on else "--color-border-strong"})"><i style="width:24px;height:24px;border-radius:99px;background:var(--color-surface)"></i></span></div>')
    return f'<div class="frame"><div class="form"><h3 class="t-h2">{L("설정", "Settings")}</h3><div>{rows}</div><div style="margin-top:24px"><p class="t-sm dim" style="margin-bottom:10px">{L("탈퇴하면 기록을 되돌릴 수 없어요.", "Deleting your account cannot be undone.")}</p><button class="btn s" style="color:var(--color-on-error-soft)">{L("탈퇴하기", "Delete account")}</button></div></div></div>'


def upload(L):
    return f'<div class="frame"><div class="form"><h3 class="t-h2">{L("파일 올리기", "Upload files")}</h3><div class="ph" style="border:2px dashed var(--color-border-strong);background:transparent;gap:10px;min-height:170px;align-content:center"><p>{L("여기에 끌어다 놓거나", "Drop files here or")}</p><button class="btn s">{L("파일 고르기", "Choose files")}</button><p class="t-cap">{L("JPG, PNG, PDF / 한 개에 20MB까지", "JPG, PNG, PDF, up to 20 MB each")}</p></div><div class="card tight"><b>photo-1.jpg</b><div class="bar" style="height:8px;margin-top:8px"><i style="width:64%"></i></div></div><div class="card tight row" style="justify-content:space-between"><div><b>scan.pdf</b><p class="msg" style="margin:0">{L("인터넷이 끊겨 멈췄어요.", "Stopped: connection lost.")}</p></div><button class="btn s">{L("다시 올리기", "Retry")}</button></div></div></div>'


def report(L):
    def bar(name, value, left, kind, word):
        return f'<div class="card tight"><div class="row" style="justify-content:space-between"><b>{name}</b><span class="badge {kind}">{word}</span></div><p class="num" style="margin:8px 0">{value}</p><div style="position:relative;height:10px;border-radius:99px;background:linear-gradient(90deg,var(--color-muted) 30%,var(--color-success-soft) 30% 70%,var(--color-muted) 70%)"><i style="position:absolute;left:{left}%;top:-4px;width:4px;height:18px;border-radius:2px;background:var(--color-foreground)"></i></div><p class="t-cap dim" style="margin-top:8px">{L("초록 구간이 정상 범위예요.", "The green zone is the normal range.")}</p></div>'
    cards = "".join(bar(*r) for r in L([("항목 A", "118", 52, "success", "정상"), ("항목 B", "27.4", 82, "warning", "조금 높음")], [("Measure A", "118", 52, "success", "Normal"), ("Measure B", "27.4", 82, "warning", "A little high")]))
    return f'<div class="frame"><div class="work"><h3 class="t-h2">{L("대체로 좋아요", "Mostly good")}</h3><p class="dim" style="margin:6px 0 4px">{L("한 가지만 다음 방문 때 다시 확인해 주세요.", "Please recheck one item at your next visit.")}</p><div class="kpis" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{cards}</div><div class="row"><button class="btn p">{L("인쇄하기", "Print")}</button><button class="btn s">{L("자세히 보기", "See details")}</button></div></div></div>'


def article(L):
    return f'<div class="frame"><article style="max-width:680px;margin:0 auto;padding:48px 24px"><h3 class="t-h1" style="font:var(--weight-h1) var(--text-h1)/var(--leading-h1) var(--font-heading)">{L("글 제목은 두 줄 안에 끝냅니다", "Keep the title within two lines")}</h3><p class="t-sm dim" style="margin:12px 0 28px">{L("2026년 12월 26일(토) / 읽는 데 4분", "Dec 26, 2026 / 4 min read")}</p><p style="font-size:var(--text-body-lg);line-height:1.75">{L("본문은 한 줄에 한글 35자에서 45자 정도로 맞추고 줄 사이를 넉넉히 둡니다. 단어 중간에서 줄이 끊기지 않게 하고, 중요한 말은 기울이지 않고 굵게 씁니다.", "Body text keeps a comfortable line length and generous leading. Emphasis uses weight, and paragraphs stay short enough to scan.")}</p></article></div>'


def pricing(L):
    plans = _items(L([("기본", "0원", "혼자 써 볼 때", "s"), ("팀", "월 29,000원", "부가세 포함, 5명까지", "p")], [("Basic", "$0", "For trying it alone", "s"), ("Team", "$29 / month", "Tax included, up to 5 people", "p")]), lambda n, p, s, k: f'<div class="card" style="{"border:2px solid var(--color-primary)" if k == "p" else ""}"><b>{n}</b><p class="num" style="margin:10px 0 4px">{p}</p><p class="t-sm dim">{s}</p><button class="btn {k}" style="width:100%;margin-top:18px">{L("시작하기", "Start")}</button></div>')
    return f'<div class="frame"><div class="work" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:20px;max-width:760px;margin:0 auto;padding:40px 20px">{plans}</div></div>'


def results(L):
    rows = _items(L([("분당 예시의원", "진료 중 / 1.2km"), ("서현 예시의원", "오후 2시 시작 / 1.8km")], [("Example Clinic East", "Open / 1.2 km"), ("Example Clinic West", "Opens 14:00 / 1.8 km")]), lambda a, b: f'<div style="padding:16px 0;border-bottom:1px solid var(--color-border)"><b style="color:var(--color-link)">{a}</b><p class="t-sm dim">{b}</p></div>')
    return f'<div class="frame"><div class="work" style="max-width:760px"><input aria-label="{L("검색", "Search")}" value="{L("소아과", "clinic")}"><div class="row" style="justify-content:space-between;margin-top:16px"><b>{L("24곳", "24 places")}</b><button class="btn s">{L("가까운 순", "Nearest first")}</button></div>{rows}</div></div>'


def error_page(L):
    return f'<div class="frame"><div style="padding:72px 24px;max-width:560px;margin:0 auto"><h3 class="t-h2">{L("찾는 화면이 없어요", "We could not find that page")}</h3><p class="dim" style="margin:10px 0 24px">{L("주소가 바뀌었거나 지워진 것 같아요. 처음 화면에서 다시 찾아 주세요.", "It may have moved or been removed. Try again from the home page.")}</p><div class="row"><button class="btn p">{L("처음 화면으로", "Go home")}</button><button class="btn s">{L("문의하기", "Contact us")}</button></div></div></div>'


SPECIAL = {"monitoring": monitoring, "detail": detail, "calendar": calendar, "editor": editor, "docs": docs, "catalog": catalog,
           "cart": cart, "checkout": checkout, "booking": booking, "settings": settings, "upload": upload, "report": report,
           "article": article, "pricing": pricing, "search-results": results, "error-page": error_page}


def kiosk_checkout(L):
    ways = "".join(f'<button class="choice {"on" if i == 0 else ""}">{x}</button>' for i, x in enumerate(L(["카드", "간편결제"], ["Card", "Wallet"])))
    return f'<p class="t-display">{L("12,000원<br>결제할게요", "Pay $12")}</p><div class="choices">{ways}</div><div class="foot"><button class="btn s">{L("이전", "Back")}</button><button class="btn p">{L("결제하기", "Pay")}</button></div>'


def kiosk_error(L):
    return f'<p class="t-display" style="margin-top:auto">{L("지금은 쓸 수<br>없어요", "Out of<br>service")}</p><p>{L("안내 데스크로 와 주시면 바로 도와드릴게요.", "Please come to the desk and we will help you.")}</p><div class="foot" style="margin-top:auto;grid-template-columns:1fr"><button class="btn p">{L("직원 부르기", "Call staff")}</button></div>'


def _phone(body, tabs=""):
    return f'<div class="frame phone"><div class="scroll">{body}</div>{tabs}</div>'


def feed(L):
    posts = _items(L([("김OO", "12분 전", "주말에 같이 하실 분 두 명 구해요.", "댓글 4"), ("이OO", "1시간 전", "처음 왔는데 어디서부터 보면 좋을까요?", "댓글 11")], [("Alex", "12 min ago", "Looking for two people this weekend.", "4 replies"), ("Sam", "1 h ago", "New here. Where should I start?", "11 replies")]),
                   lambda n, t, x, c: f'<div style="padding:14px 0;border-bottom:1px solid var(--color-border)"><p class="t-sm"><b>{n}</b> <span class="dim">{t}</span></p><p style="margin:6px 0 10px">{x}</p><p class="t-sm dim">{c}</p></div>')
    return _phone(f'<div class="row" style="justify-content:space-between"><h3 class="t-h2">{L("새 글", "Latest")}</h3><button class="btn p">{L("글쓰기", "Post")}</button></div><div>{posts}</div>')


def profile(L):
    rows = "".join(f'<div style="padding:14px 0;border-bottom:1px solid var(--color-border)">{x}</div>' for x in L(["예약 내역", "저장한 항목", "결제 수단", "로그아웃"], ["Bookings", "Saved", "Payment methods", "Sign out"]))
    return _phone(f'<div class="row"><div class="ph" style="width:64px;height:64px;min-height:0;border-radius:99px;padding:0">{L("사진", "Photo")}</div><div><b>{L("홍길동 님", "Alex Kim")}</b><p class="t-sm dim">{L("2024년부터 이용", "Member since 2024")}</p></div></div><button class="btn s">{L("내 정보 고치기", "Edit profile")}</button><div>{rows}</div>')


def notifications(L):
    rows = _items(L([("내일 오전 11:00 예약이 있어요", "방금", True), ("결제가 끝났어요", "어제", False)], [("You have a booking tomorrow at 11:00", "Now", True), ("Payment complete", "Yesterday", False)]),
                  lambda a, t, new: f'<div style="padding:14px 0;border-bottom:1px solid var(--color-border)"><p>{"<b>" + a + "</b>" if new else a}</p><p class="t-sm dim">{t}{L(" / 안 읽음", " / Unread") if new else ""}</p></div>')
    return _phone(f'<div class="row" style="justify-content:space-between"><h3 class="t-h2">{L("알림", "Alerts")}</h3><button class="btn s">{L("모두 읽음", "Mark all read")}</button></div><div>{rows}</div>')


def onboarding(L):
    return _phone(f'<div class="ph" style="min-height:280px">{L("실제 화면 그림 자리", "Real product image")}</div><h3 class="t-h2">{L("예약을 잊지 않게 알려 드려요", "Never miss a booking")}</h3><p class="dim">{L("하루 전과 한 시간 전에 알림을 보내요.", "We remind you a day and an hour before.")}</p>',
                  f'<div style="padding:16px;display:grid;gap:8px"><button class="btn p">{L("알림 받기", "Turn on reminders")}</button><button class="btn s">{L("나중에 할게요", "Not now")}</button></div>')


def media(L):
    return f'<div class="frame"><div class="ph" style="border-radius:0;min-height:260px">{L("영상 자리", "Video")}</div><div class="work"><div class="bar" style="height:6px"><i></i></div><div class="row" style="justify-content:space-between;margin-top:12px"><div class="row"><button class="btn p">{L("재생", "Play")}</button><button class="btn s">{L("자막 켜기", "Captions on")}</button></div><span class="tabular dim">1:12 / 3:40</span></div></div></div>'


def login(L):
    return f'<div class="frame"><form class="form" style="max-width:400px" onsubmit="return false"><h3 class="t-h2">{L("로그인", "Sign in")}</h3><div><label for="lg-a">{L("이메일", "Email")}</label><input id="lg-a" type="email" autocomplete="username"></div><div><label for="lg-b">{L("비밀번호", "Password")}</label><input id="lg-b" type="password" autocomplete="current-password" class="bad" aria-invalid="true"><p class="msg">{L("이메일이나 비밀번호가 맞지 않아요.", "The email or password does not match.")}</p></div><button class="btn p">{L("로그인하기", "Sign in")}</button><p class="t-sm" style="text-align:center"><a href="#" style="color:var(--color-link)">{L("비밀번호를 잊었어요", "Forgot password")}</a></p></form></div>'


def compare(L):
    rows = _items(L([("가격", "월 9,000원", "월 29,000원"), ("인원", "1명", "5명까지"), ("보관 기간", "30일", "1년")], [("Price", "$9 / month", "$29 / month"), ("People", "1", "Up to 5"), ("History", "30 days", "1 year")]), lambda a, b, c: f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>")
    return f'<div class="frame"><div class="work wrap"><table><tr><th></th><th>{L("기본", "Basic")}</th><th>{L("팀", "Team")}</th></tr>{rows}</table></div></div>'


SPECIAL.update({"feed": feed, "profile": profile, "notifications": notifications, "onboarding": onboarding, "media": media, "login": login, "compare": compare})
