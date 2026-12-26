const $ = (id) => document.getElementById(id);
const form = $("form");
const pick = { kind: "care", doctor: "any", date: null, time: null };
let data = null;      // 마지막으로 받은 시간표
let booking = null;   // 확정된 예약
let editing = false;  // 예약을 바꾸는 중
let request = 0, holdTimer = 0, skeletonTimer = 0, sending = false;

/* ---------- 표기 ---------- */
const WEEK = "일월화수목금토";
const asDate = (date) => new Date(`${date}T00:00:00`);
const dayText = (date) => { const d = asDate(date); return `${d.getMonth() + 1}월 ${d.getDate()}일(${WEEK[d.getDay()]})`; };
const timeText = (time) => { const [h, m] = time.split(":").map(Number); return `${h < 12 ? "오전" : "오후"}\u00a0${h % 12 || 12}:${String(m).padStart(2, "0")}`; };
const clock = (d) => timeText(`${d.getHours()}:${d.getMinutes()}`);
const kindOf = (id) => Clinic.KINDS.find((k) => k.id === id);
const doctorName = (id) => Clinic.DOCTORS.find((d) => d.id === id)?.name ?? "선생님 상관없음";
const el = (tag, props = {}, ...children) => { const n = Object.assign(document.createElement(tag), props); n.append(...children); return n; };
const icon = (...ids) => { const n = el("span", { className: "pic", ariaHidden: "true" }); n.innerHTML = ids.map((id) => `<svg><use href="#${id}"/></svg>`).join(""); return n; };

/* ---------- 숲 ---------- */
/** 고른 시간에 맞춰 해를 옮기고 하늘빛을 바꾼다. */
function sky(time) {
  const [h, m] = (time || "13:00").split(":").map(Number);
  const t = Math.min(1, Math.max(0, (h * 60 + m - 540) / 540)); // 오전 9:00 = 0, 오후 6:00 = 1
  const scene = $("scene");
  scene.dataset.sky = t < 0.28 ? "morning" : t < 0.72 ? "noon" : "late";
  scene.style.setProperty("--x", t);
  scene.style.setProperty("--y", 1 - (2 * t - 1) ** 2);
}

/* ---------- 고르기 ---------- */
function radio(group, value, props, ...content) {
  const { className = "", label = "", ...rest } = props;
  const input = el("input", { type: "radio", name: group, value, ...rest });
  if (label) input.setAttribute("aria-label", label);
  return el("label", { className }, input, ...content);
}

const FACES = { any: ["rabbit-head", "bear-head"], kim: ["rabbit-head"], lee: ["bear-head"] };
function renderFixed() {
  $("kinds").replaceChildren(...Clinic.KINDS.map((k) =>
    radio("kind", k.id, { className: "tile", checked: k.id === pick.kind }, el("span", {}, icon(`i-${k.id}`), el("b", { textContent: k.name })))));
  $("doctors").replaceChildren(...[{ id: "any", name: "상관없음" }, ...Clinic.DOCTORS].map((d) =>
    radio("doctor", d.id, { className: "tile face", checked: d.id === pick.doctor }, el("span", {}, icon(...FACES[d.id]), el("b", { textContent: d.name })))));
}

const free = (day) => day.slots.filter((s) => s.doctors.length);
const dayOf = (date) => data?.days.find((d) => d.date === date);

function renderDates() {
  const head = data.days.slice(0, 7).map((d) => { const w = asDate(d.date).getDay(); return el("span", { className: `weekday w${w}`, textContent: WEEK[w], ariaHidden: "true" }); });
  const cells = data.days.map((d, i) => {
    const date = asDate(d.date), left = free(d).length;
    const status = d.closed || !d.works || !d.slots.length ? (i === 0 && !d.closed && d.works ? "끝남" : "휴진") : left ? `${left}자리` : "마감";
    const off = status === "휴진" || status === "끝남";
    return radio("date", d.date, { className: `day ${left ? "" : "none"} ${left && left < 4 ? "few" : ""}`, disabled: off, checked: d.date === pick.date, label: `${dayText(d.date)} ${left ? `${left}자리 남음` : status}` },
      el("span", {}, el("b", { textContent: date.getDate() === 1 ? `${date.getMonth() + 1}/1` : date.getDate() }), el("small", { textContent: i === 0 && left ? "오늘" : status })));
  });
  $("dates").replaceChildren(...head, ...cells);
  renderSoonest();
}

function renderTimes() {
  const day = dayOf(pick.date);
  $("time-title").textContent = day ? `${dayText(pick.date)} 시간` : "시간";
  if (!day) return $("times").replaceChildren();
  const groups = [["오전", (h) => h < 12], ["오후", (h) => h >= 12]].map(([name, test]) => {
    const slots = day.slots.filter((s) => test(+s.time.slice(0, 2)));
    return slots.length ? el("div", { className: "half" }, el("h3", { textContent: name }), el("div", { className: "slots" }, ...slots.map((s) => {
      const mine = editing && booking.date === pick.date && booking.time === s.time;
      const open = s.doctors.length > 0;
      const word = mine ? "내 예약" : open ? "" : "마감";
      return radio("time", s.time, { className: "slot", disabled: !open || mine, checked: s.time === pick.time, label: `${timeText(s.time)} ${word}`.trim() },
        el("span", {}, el("b", { textContent: timeText(s.time).slice(3) }), word && el("small", { textContent: word })));
    }))) : "";
  });
  $("times").replaceChildren(...groups);
}

/* ---------- 안내 ---------- */
function notice(kind, text, buttons = []) {
  $("time-notice").replaceChildren(...(text ? [el("div", { className: `notice ${kind}` }, el("p", { textContent: text }),
    buttons.length ? el("div", { className: "actions" }, ...buttons.map(([label, onclick]) => el("button", { type: "button", className: "btn quiet", textContent: label, onclick }))) : "")] : []));
}

/** 같은 날 가까운 시간부터, 없으면 다음 빈 날에서 찾는다. */
function nearest(date, time, count) {
  const minutes = (t) => t.split(":").reduce((h, m) => h * 60 + +m);
  const same = date && time ? free(dayOf(date)).sort((a, b) => Math.abs(minutes(a.time) - minutes(time)) - Math.abs(minutes(b.time) - minutes(time))).map((s) => [date, s.time]) : [];
  const later = data.days.filter((d) => !date || d.date > date).flatMap((d) => free(d).map((s) => [d.date, s.time]));
  return [...same, ...later].slice(0, count);
}
/** 아픈 아이를 데려오는 분이 가장 먼저 찾는 것: 제일 빠른 시간. */
function renderSoonest() {
  const first = nearest(null, null, 1)[0];
  const box = $("soonest");
  if (!first || editing || pick.time) return box.replaceChildren();
  const [date, time] = first;
  const when = date === data.days[0].date ? `오늘 ${timeText(time)}` : `${dayText(date)} ${timeText(time)}`;
  box.replaceChildren(el("button", { type: "button", className: "soonest", onclick: () => choose(date, time, true) },
    el("span", {}, el("small", { textContent: "가장 빠른 시간" }), el("b", { textContent: when })), el("i", { textContent: "고르기" })));
}
const quick = (date, time) => [date === pick.date ? timeText(time) : `${dayText(date)} ${timeText(time)}`, () => choose(date, time, true)];

function explainDay() {
  const day = dayOf(pick.date);
  if (!day) {
    const next = data && nearest(null, null, 1)[0];
    return next ? notice() : notice("info", "앞으로 2주 동안 빈 시간이 없습니다. 병원에 전화해 주시면 취소된 자리를 안내해 드립니다.");
  }
  if (free(day).length) return notice();
  const next = nearest(pick.date, null, 1)[0];
  notice("info", next ? `${dayText(pick.date)}은 모두 찼습니다. 그다음 빠른 시간은 아래와 같습니다.` : `${dayText(pick.date)}부터는 모두 찼습니다. 앞쪽 날짜를 골라 주세요.`, next ? [quick(...next)] : []);
}

/* ---------- 요약과 시간 잡아 두기 ---------- */
function renderSummary() {
  const when = pick.time && `${dayText(pick.date)} ${timeText(pick.time)}`;
  $("headline").textContent = when ? `${when}에 뵙겠습니다.` : "평일은 오전\u00a09:00부터 오후\u00a06:00까지, 토요일은 오후\u00a01:00까지 진료합니다.";
  $("kind-note").textContent = kindOf(pick.kind).note;
  $("what").textContent = `${kindOf(pick.kind).name}, ${doctorName(assigned() ?? pick.doctor)}`;
  $("submit").textContent = sending ? (editing ? "바꾸는 중" : "예약하는 중") : !when ? "시간을 골라 주세요" : `${when}${editing ? "으로 바꾸기" : " 예약하기"}`;
  sky(pick.time);
  if (data) renderSoonest();
  const p = $("policy");
  if (!pick.time) return void (p.textContent = "진료 전날 오후\u00a06:00까지 바꾸거나 취소할 수 있습니다.");
  const limit = deadline(pick.date);
  p.textContent = limit > Clinic.now() ? `${dayText(Clinic.iso(limit))} 오후\u00a06:00까지 바꾸거나 취소할 수 있습니다.` : "진료가 가까워 온라인으로 바꾸거나 취소할 수 없습니다. 병원에 전화해 주세요.";
}
const deadline = (date) => { const d = asDate(date); d.setDate(d.getDate() - 1); d.setHours(18); return d; };
const assigned = () => dayOf(pick.date)?.slots.find((s) => s.time === pick.time)?.doctors[0];

function hold() {
  clearTimeout(holdTimer);
  $("hold").textContent = "";
  if (!pick.time) return;
  $("hold").textContent = `${clock(new Date(Clinic.now().getTime() + Clinic.HOLD_MS))}까지 잡아 둡니다.`;
  holdTimer = setTimeout(() => {
    if (sending) return;
    const { date, time } = pick;
    pick.time = null;
    $("hold").textContent = "";
    renderTimes(); renderSummary();
    notice("warning", `${timeText(time)}을 잡아 둔 시간이 지났습니다. 아직 비어 있으면 다시 잡을 수 있습니다.`, [["다시 잡기", () => choose(date, time, true)]]);
  }, Clinic.HOLD_MS);
}

function choose(date, time, focus) {
  pick.date = date; pick.time = time;
  notice(); setError("time", ""); renderDates(); renderTimes(); hold(); renderSummary();
  if (focus) document.querySelector(`input[name=time][value="${time}"]`)?.focus();
}

/* ---------- 시간표 받기 ---------- */
async function load() {
  const mine = ++request;
  const box = $("times");
  box.setAttribute("aria-busy", "true");
  clearTimeout(skeletonTimer);
  skeletonTimer = setTimeout(() => {
    notice();
    if (!data) $("dates").replaceChildren(...Array.from({ length: 14 }, () => el("span", { className: "bone day-bone" })));
    box.replaceChildren(el("p", { className: "dim", textContent: "시간표를 불러오고 있습니다." }), el("div", { className: "slots" }, ...Array.from({ length: 12 }, () => el("span", { className: "bone" }))));
  }, data ? 1000 : 300);
  try {
    const result = await Clinic.schedule(pick.kind, pick.doctor);
    if (mine !== request) return;
    data = result;
    const lost = pick.time && !free(dayOf(pick.date)).some((s) => s.time === pick.time) ? pick.time : null;
    if (lost) pick.time = null;
    if (!pick.date || !dayOf(pick.date)?.slots.length) pick.date = nearest(null, null, 1)[0]?.[0] ?? null;
    renderDates(); renderTimes(); explainDay();
    if (lost) { hold(); notice("info", `${timeText(lost)}에는 이 진료를 예약할 수 없습니다. 시간을 다시 골라 주세요.`); }
    renderSummary();
  } catch {
    if (mine !== request) return;
    if (data) { renderDates(); renderTimes(); } else { $("dates").replaceChildren(); box.replaceChildren(); }
    $("date-field").hidden = !data;
    notice("error", "시간표를 불러오지 못했습니다. 인터넷 연결을 확인하고 다시 눌러 주세요.", [["다시 불러오기", load]]);
    return;
  } finally {
    if (mine === request) { clearTimeout(skeletonTimer); box.removeAttribute("aria-busy"); }
  }
  $("date-field").hidden = false;
}

/* ---------- 입력 확인 ---------- */
const digits = (v) => v.replace(/\D/g, "");
const rules = {
  child: (v) => (v.trim() ? "" : "아이 이름을 적어 주세요."),
  birth: (v) => {
    const n = digits(v);
    if (!n) return "아이 생년월일을 적어 주세요.";
    if (n.length !== 8) return "20230415처럼 숫자 8자리로 적어 주세요.";
    const date = `${n.slice(0, 4)}-${n.slice(4, 6)}-${n.slice(6)}`, d = asDate(date);
    if (isNaN(d) || Clinic.iso(d) !== date) return "달력에 없는 날짜입니다. 다시 확인해 주세요.";
    if (d > Clinic.now()) return "오늘보다 뒤의 날짜입니다. 다시 확인해 주세요.";
    return Clinic.now().getFullYear() - d.getFullYear() > 19 ? "보호자가 아닌 아이의 생년월일을 적어 주세요." : "";
  },
  phone: (v) => (!digits(v) ? "보호자 휴대폰 번호를 적어 주세요." : /^01[016789]\d{7,8}$/.test(digits(v)) ? "" : "010으로 시작하는 번호 11자리를 적어 주세요."),
  agree: () => ($("agree").checked ? "" : "동의해 주셔야 예약할 수 있습니다."),
};
function setError(name, text) {
  if (name === "time") return $("time-field").classList.toggle("missing", !!text);
  $(name).setAttribute("aria-invalid", String(!!text));
  $(`${name}-msg`).textContent = text;
}
function tidy(name) {
  const n = digits($(name).value);
  if (name === "birth" && n.length === 8) $(name).value = `${n.slice(0, 4)}.${n.slice(4, 6)}.${n.slice(6)}`;
  if (name === "phone" && /^01\d{8,9}$/.test(n)) $(name).value = n.replace(/^(\d{3})(\d+)(\d{4})$/, "$1-$2-$3");
}

/* ---------- 보내기 ---------- */
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  if (sending) return;
  $("submit-error").textContent = "";
  const bad = Object.keys(rules).filter((name) => { const text = rules[name]($(name).value); setError(name, text); return text; });
  if (!pick.time) {
    setError("time", "missing");
    if (data && dayOf(pick.date) && free(dayOf(pick.date)).length) notice("error", "예약할 시간을 골라 주세요.");
    $("time-field").scrollIntoView({ block: "center" });
    return $("time-title").focus({ preventScroll: true });
  }
  if (bad.length) return $(bad[0]).focus();
  sending = true; $("submit").setAttribute("aria-disabled", "true"); renderSummary();
  const order = { kind: pick.kind, doctor: assigned(), date: pick.date, time: pick.time, child: $("child").value.trim() };
  try {
    booking = await Clinic.book(order, editing ? booking : null);
    clearTimeout(holdTimer);
    const changed = editing;
    editing = false; $("editing").hidden = true;
    showDone(changed ? "예약을 바꿨습니다" : "예약했습니다");
  } catch (error) {
    if (error?.code === "taken") {
      const { date, time } = pick;
      pick.time = null; hold();
      data = await Clinic.schedule(pick.kind, pick.doctor).catch(() => data);
      renderDates(); renderTimes();
      const near = nearest(date, time, 3);
      notice("error", `방금 다른 분이 ${timeText(time)}을 예약했습니다. 적어 주신 내용은 그대로 있으니 시간만 다시 골라 주세요.`, near.map((n) => quick(...n)));
      $("time-field").scrollIntoView({ block: "center" });
      $("time-title").focus({ preventScroll: true });
    } else {
      $("submit-error").textContent = "예약을 보내지 못했습니다. 적어 주신 내용은 그대로 있습니다. 인터넷 연결을 확인하고 다시 눌러 주세요.";
    }
  } finally {
    sending = false; $("submit").removeAttribute("aria-disabled"); renderSummary();
  }
});

/* ---------- 확정, 변경, 취소 ---------- */
function showDone(title, cancelled = false) {
  const b = booking, view = $("done");
  form.hidden = true; view.hidden = false; $("intro").hidden = true;
  $("scene").dataset.done = cancelled ? "cancelled" : "yes";
  sky(b.time);
  view.classList.toggle("cancelled", cancelled);
  view.querySelector("h1").textContent = title;
  view.querySelector(".lead span").textContent = dayText(b.date);
  view.querySelector(".lead b").textContent = timeText(b.time);
  const rows = cancelled ? [["아이", `${b.child} 님`], ["진료", kindOf(b.kind).name]] : [
    ["아이", `${b.child} 님`], ["진료", kindOf(b.kind).name], ["선생님", doctorName(b.doctor)], ["준비", `10분 전까지 와 주세요. ${kindOf(b.kind).bring}`],
    ["변경과 취소", deadline(b.date) > Clinic.now() ? `${dayText(Clinic.iso(deadline(b.date)))} 오후\u00a06:00까지` : "병원에 전화해 주세요."]];
  view.querySelector("dl").replaceChildren(...rows.flatMap(([a, c]) => [el("dt", { textContent: a }), el("dd", { textContent: c })]));
  const button = (label, kind, onclick) => el("button", { type: "button", className: `btn ${kind}`, textContent: label, onclick });
  const online = deadline(b.date) > Clinic.now();
  view.querySelector(".actions").replaceChildren(...(cancelled ? [button("다시 예약하기", "primary", restart)] :
    [button("달력에 넣기", "primary", saveCalendar), ...(online ? [button("예약 바꾸기", "quiet", change), button("예약 취소하기", "quiet danger", askCancel)] : [])]));
  scrollTo(0, 0);
  view.querySelector("h1").focus({ preventScroll: true });
}
function showForm() {
  $("done").hidden = true; form.hidden = false; $("intro").hidden = false;
  delete $("scene").dataset.done;
  scrollTo(0, 0); $("intro").querySelector("h1").focus({ preventScroll: true });
}
function change() {
  editing = true;
  Object.assign(pick, { kind: booking.kind, date: booking.date, time: null });
  $("editing").hidden = false;
  $("editing").querySelector("p").textContent = `지금 예약은 ${dayText(booking.date)} ${timeText(booking.time)}입니다. 새 시간을 확정할 때까지 그대로 있습니다.`;
  hold(); renderFixed(); showForm(); renderSummary(); load();
}
$("stop-editing").onclick = () => { editing = false; $("editing").hidden = true; clearTimeout(holdTimer); showDone("예약했습니다"); };
function restart() { booking = null; pick.time = null; hold(); showForm(); renderSummary(); load(); }
function askCancel() {
  $("cancel-text").textContent = `${dayText(booking.date)} ${timeText(booking.time)} 예약입니다. 취소하면 이 시간은 다른 분이 예약할 수 있습니다.`;
  $("cancel-dialog").showModal();
}
$("cancel-dialog").addEventListener("submit", (e) => { if (e.submitter?.value === "cancel") { e.currentTarget.close(); Clinic.release(booking); showDone("예약을 취소했습니다", true); } });

function saveCalendar() {
  const stamp = (date, time) => `${date.replaceAll("-", "")}T${time.replace(":", "")}00`;
  const end = new Date(`${booking.date}T${booking.time}:00`); end.setMinutes(end.getMinutes() + 20);
  const endTime = `${String(end.getHours()).padStart(2, "0")}:${String(end.getMinutes()).padStart(2, "0")}`;
  const ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//kevin9327ui//clinic-booking//KO", "BEGIN:VEVENT", `UID:${booking.date}-${booking.time.replace(":", "")}@example.invalid`,
    `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, "")}`, `DTSTART;TZID=Asia/Seoul:${stamp(booking.date, booking.time)}`, `DTEND;TZID=Asia/Seoul:${stamp(booking.date, endTime)}`,
    `SUMMARY:새싹숲소아청소년과 ${kindOf(booking.kind).name}`, `DESCRIPTION:${kindOf(booking.kind).bring}`, "END:VEVENT", "END:VCALENDAR", ""].join("\r\n");
  const url = URL.createObjectURL(new Blob([ics], { type: "text/calendar;charset=utf-8" }));
  el("a", { href: url, download: "진료예약.ics" }).click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/* ---------- 이벤트 ---------- */
form.addEventListener("change", ({ target: t }) => {
  if (t.name === "kind" || t.name === "doctor") { pick[t.name] = t.value; renderSummary(); load(); }
  if (t.name === "date") { pick.date = t.value; pick.time = null; hold(); renderTimes(); explainDay(); renderSummary(); }
  if (t.name === "time") { pick.time = t.value; notice(); setError("time", ""); hold(); renderSummary(); }
  if (t.name === "agree" && t.checked) setError("agree", "");
});
for (const name of ["child", "birth", "phone"]) {
  $(name).addEventListener("blur", () => { if ($(name).value.trim()) { tidy(name); setError(name, rules[name]($(name).value)); } });
  $(name).addEventListener("input", () => { if ($(name).getAttribute("aria-invalid") === "true" && !rules[name]($(name).value)) setError(name, ""); });
}
function network() {
  $("offline").hidden = navigator.onLine;
  $("offline").textContent = navigator.onLine ? "" : `인터넷이 끊겼습니다.${data ? ` ${clock(data.receivedAt)}에 받은 시간표를 보여 드리고 있습니다.` : ""} 연결되면 다시 불러옵니다.`;
}
addEventListener("offline", network);
addEventListener("online", () => { network(); if (!form.hidden) load(); });

$("states").append(...[["", "기본"], ["loading", "불러오는 중"], ["full", "거의 마감"], ["error", "불러오기 실패"], ["taken", "방금 다른 분이 예약한 시간"], ["expired", "잡아 둔 시간 지남"], ["send-error", "보내기 실패"]]
  .map(([s, name]) => { const q = new URLSearchParams(location.search); s ? q.set("state", s) : q.delete("state"); return el("a", { href: `?${q}`, textContent: name }); }));
renderFixed(); renderSummary(); network(); load();
