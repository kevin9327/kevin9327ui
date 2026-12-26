"""Turn a Korean (or English) request into product, screen, device and search terms."""
import json
import re
from functools import lru_cache

from . import DATA

HANGUL = re.compile(r"[가-힣]")
# What may directly follow a one- or two-syllable word. Without this, "펫" would
# match inside "카펫" and "스파" inside "스파게티".
_SUFFIX = ("앱|어플|샵|숍|몰|사이트|홈페이지|페이지|화면|용|형|의|을|를|이|가|은|는|에|와|과|도|로|으로|나|랑|"
           "하게|하고|하는|한|해|적|관리|예약|서비스|플랫폼|시스템|프로그램|관|점|집|업체|회사|병원|의원|고객|"
           "정보|목록|게시판|커뮤니티|쇼핑몰|대시보드|검색|상담|주문|결제|처럼|같은|느낌|버튼|창|폼|색|톤|메시지|"
           "키오스크|매장|만|부터|까지|인데|이고|이랑|측정|진행|안내|일|때|들|님")
_STOP = set("앱 어플 웹 사이트 페이지 화면 만들어줘 만들어 만들 만들기 해줘 해주세요 주세요 디자인 느낌 스타일 "
            "좀 그리고 있는 있게 위한 하는 으로 로 용 톤 색 서비스 프로그램 시스템 관리 관련 새 우리 정도 같은 "
            "필요해 필요 싶어 싶은데 되는 보기 좋게 하고 하게 한 을 를 이 가 은 는 의 에 에서 와 과 도 들 및 "
            "바꿔줘 고쳐줘 추천 추천해줘 개선 개선해줘 정리 정리해줘 구성 구성해줘 여러 간단한 간단히 "
            "보는 하나 하나만 사내 업무 예쁘게 예쁜 이쁘게 이쁜 잘 업체 회사 매장 고객 정보 안내 현황 전용 버전 기능".split())


def has_hangul(text):
    return bool(HANGUL.search(text or ""))


@lru_cache(maxsize=None)
def _pattern(alias):
    body = r"\s*".join(re.escape(p) for p in alias.split())
    if not HANGUL.search(alias):
        return re.compile(r"(?<![A-Za-z0-9])" + body + r"(?![A-Za-z0-9])", re.I)
    if re.match(r"[A-Za-z0-9]", alias):
        body = r"(?<![A-Za-z0-9])" + body
    if len(HANGUL.findall(alias)) <= 2:
        return re.compile(r"(?<![가-힣])" + body + r"(?=$|[^가-힣]|" + _SUFFIX + ")", re.I)
    return re.compile(body, re.I)


def _size(alias):
    return len(HANGUL.findall(alias)) or max(2, len(alias) / 3)


@lru_cache(maxsize=None)
def products():
    return json.loads((DATA / "ko-products.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=None)
def screens():
    return json.loads((DATA / "screens.json").read_text(encoding="utf-8"))


def _adverb(word):
    """따뜻한 -> 따뜻하게, 귀여운 -> 귀엽게, 재미있는 -> 재미있게"""
    if word.endswith("한") and len(word) > 1:
        return word[:-1] + "하게"
    if word.endswith("있는"):
        return word[:-1] + "게"
    if word.endswith("운") and len(word) > 2 and (ord(word[-2]) - 0xAC00) % 28 == 0:
        return word[:-2] + chr(ord(word[-2]) + 17) + "게"
    return None


@lru_cache(maxsize=None)
def terms():
    rows, group = [], ""
    for line in (DATA / "ko-terms.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("["):
            group = line[1:-1]
        else:
            ko, en = line.split("=", 1)
            ko, en = ko.strip(), en.strip()
            rows.append((ko, en, group))
            if group == "mood" and _adverb(ko):
                rows.append((_adverb(ko), en, group))
    return sorted(rows, key=lambda r: -len(r[0]))


def match_products(text):
    """[(score, product type, matched word, is_generic)], best first."""
    hits = []
    for name, group in products().items():
        best = None
        for kind, weight in (("strong", 1.0), ("weak", 0.4)):
            for alias in group[kind]:
                m = _pattern(alias).search(text)
                if m:
                    cand = (_size(alias) * weight - m.start() / 1000, name, alias, kind == "weak")
                    if best is None or cand[0] > best[0]:
                        best = cand
        if best:
            hits.append(best)
    return sorted(hits, reverse=True)


def match_screens(text):
    """Screens named in the text, longest names first, without overlapping words."""
    found = []
    for screen in screens():
        for alias in screen["aliases"]:
            for m in _pattern(alias).finditer(text):
                found.append((m.end() - m.start(), m.start(), m.end(), screen["id"], alias))
    found.sort(key=lambda f: (-f[0], f[1]))
    used, out = [], []
    for _, start, end, sid, alias in found:
        if any(start < e and s < end for s, e in used):
            continue
        used.append((start, end))
        if sid not in [o[0] for o in out]:
            out.append((sid, alias, start))
    return [(sid, alias) for sid, alias, _ in sorted(out, key=lambda o: o[2])]


DEVICES = (
    ("kiosk", ("키오스크", "무인 단말기", "무인주문기", "테이블오더", "사이니지", "kiosk", "self-service terminal")),
    ("mobile", ("모바일", "아이폰", "안드로이드", "스마트폰", "휴대폰", "앱", "어플", "플러터",
                "mobile", "iphone", "android", "ios", "flutter", "app")),
    ("desktop", ("데스크톱", "윈도우", "PC", "WPF", "desktop", "windows")),
)


def match_device(text):
    for device, words in DEVICES:
        for word in words:
            if word in ("앱", "어플"):
                if re.search(r"(?<!웹)" + word + r"(?=$|[^가-힣]|[을를이가은는의에도])", text):
                    return device
            elif _pattern(word).search(text):
                return device
    return None


def translate(text):
    """Map known Korean words to English search terms and report what was not understood."""
    rest, left, out, groups = text, text, [], {}
    for ko, en, group in terms():
        pattern = _pattern(ko)
        if pattern.search(rest):
            rest = pattern.sub(" ", rest)
            out.append(en)
            groups.setdefault(group, []).append(en)
    known = [a for _, name, _, _ in match_products(text) for a in products()[name]["strong"] + products()[name]["weak"]]
    known += [a for screen in screens() for a in screen["aliases"] if has_hangul(a)]
    for alias in sorted(known, key=len, reverse=True):
        left = _pattern(alias).sub(" ", left)
    for ko, _, _ in terms():
        left = _pattern(ko).sub(" ", left)
    english = re.findall(r"[A-Za-z0-9#][A-Za-z0-9#+./-]*", text)
    unknown = [w for w in re.findall(r"[가-힣]+", left)
               if w not in _STOP and re.sub(r"(으로|에서|하게|하고|[은는이가을를의에도로와과])$", "", w) not in _STOP
               and len(w) > 1]
    words = " ".join(english + out).split()
    return {"english": " ".join(dict.fromkeys(words)), "groups": groups, "unknown": unknown}
