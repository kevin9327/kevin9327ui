/* 가짜 병원 서버. 실제 서비스에서는 이 파일만 진짜 API 호출로 바꾸면 됩니다. */
const Clinic = (() => {
  const params = new URLSearchParams(location.search);
  const state = params.get("state");
  const opened = Date.now();
  // ?today=2026-12-28 로 날짜를 고정하면 언제 열어도 같은 화면이 나옵니다.
  const base = /^\d{4}-\d{2}-\d{2}$/.test(params.get("today") || "") ? new Date(`${params.get("today")}T08:40:00`) : new Date();
  const now = () => new Date(base.getTime() + (Date.now() - opened));

  const KINDS = [
    { id: "care", name: "일반 진료", note: "열, 기침, 배앓이처럼 아플 때", bring: "먹고 있는 약이 있으면 가져와 주세요." },
    { id: "shot", name: "예방접종", note: "맞을 백신은 병원에서 확인합니다", bring: "아기수첩을 가져와 주세요." },
    { id: "check", name: "영유아 검진", note: "평일 오후에만 합니다", bring: "문진표를 미리 작성해 주세요." },
  ];
  const DOCTORS = [
    { id: "kim", name: "김하린 원장", days: [1, 2, 3, 4, 5] },
    { id: "lee", name: "이도윤 원장", days: [2, 3, 4, 5, 6] },
  ];
  // 날짜가 고정된 공휴일만 넣었습니다. 설날, 추석, 대체공휴일은 실제 서버가 알려 줘야 합니다.
  const HOLIDAYS = ["01-01", "03-01", "05-05", "06-06", "08-15", "10-03", "10-09", "12-25"];
  const HOLD_MS = state === "expired" ? 3000 : 5 * 60 * 1000;

  const pad = (n) => String(n).padStart(2, "0");
  const iso = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const wait = (ms) => new Promise((done) => setTimeout(done, ms));
  const taken = new Set();
  let failures = state === "error" || state === "send-error" ? 1 : 0;
  let surprises = state === "taken" ? 1 : 0;

  function busy(key) { // 같은 날짜와 시간은 늘 같은 결과가 나오는 간단한 해시
    let h = 2166136261;
    for (const c of key) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
    return ((h ^ (h >>> 13)) >>> 0) % 100;
  }

  function times(day, kind) {
    const weekday = day.getDay();
    const range = (from, to, step) => Array.from({ length: Math.floor((to - from) / step) + 1 }, (_, i) => from + i * step);
    let minutes = weekday === 6 ? range(540, 760, 20) : [...range(540, 700, 20), ...range(840, 1060, 20)];
    if (kind === "check") minutes = weekday === 6 ? [] : range(840, 1040, 40);
    return minutes.map((m) => `${pad(Math.floor(m / 60))}:${pad(m % 60)}`);
  }

  async function schedule(kind, doctor) {
    await wait(state === "loading" ? 4000 : 250);
    if (!navigator.onLine || (state === "error" && failures-- > 0)) throw { code: "network" };
    const days = [];
    for (let i = 0; i < 14; i++) {
      const day = new Date(base.getFullYear(), base.getMonth(), base.getDate() + i);
      const date = iso(day);
      const closed = day.getDay() === 0 || HOLIDAYS.includes(date.slice(5));
      const full = state === "full" ? i < 6 : i === 2;
      const slots = closed ? [] : times(day, kind)
        .filter((t) => new Date(`${date}T${t}:00`) > now())
        .map((time) => ({
          time,
          doctors: DOCTORS.filter((d) => d.days.includes(day.getDay()) && (doctor === "any" || doctor === d.id))
            .map((d) => d.id)
            .filter((id) => !full && !taken.has(`${date} ${time} ${id}`) && busy(`${date}${time}${id}`) > (day.getDay() === 1 ? 72 : 55)),
        }));
      days.push({ date, closed, slots, works: DOCTORS.some((d) => d.days.includes(day.getDay()) && (doctor === "any" || doctor === d.id)) });
    }
    return { days, receivedAt: now() };
  }

  async function book(request, previous) {
    await wait(900);
    if (!navigator.onLine || (state === "send-error" && failures-- > 0)) throw { code: "network" };
    const key = `${request.date} ${request.time} ${request.doctor}`;
    if (surprises-- > 0 || taken.has(key)) {
      DOCTORS.forEach((d) => taken.add(`${request.date} ${request.time} ${d.id}`));
      throw { code: "taken" };
    }
    if (previous) release(previous);
    taken.add(key);
    return { ...request };
  }

  function release(b) { taken.delete(`${b.date} ${b.time} ${b.doctor}`); }

  return { KINDS, DOCTORS, HOLD_MS, now, iso, schedule, book, release };
})();
