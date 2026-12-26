"""Offline review of a DESIGN.md: broken references, contrast, section order, states, Korean rules."""
import re

from . import color as C, text as T, yamlmini

ORDER = ["overview", "colors", "typography", "layout", "elevation & depth", "shapes", "motion & micro-interaction",
         "voice & content strategy", "components", "do's and don'ts"]
ALIAS = {"brand & style": "overview", "layout & spacing": "layout", "elevation": "elevation & depth",
         "motion & micro-interactions": "motion & micro-interaction", "motion": "motion & micro-interaction"}


def review(source):
    found = []
    add = lambda level, rule, message: found.append({"level": level, "rule": rule, "message": message})
    tokens, body = yamlmini.front_matter(source)
    if tokens is None:
        add("error", "front-matter", "no YAML token block at the top of the file")
        return found
    if "primary" not in tokens.get("colors", {}):
        add("error", "colors", "colors.primary is missing")
    head = source[:len(source) - len(body)]
    for ref in sorted(set(re.findall(r"\{((?:colors|typography|rounded|spacing|motion|components)\.[\w.-]+)\}", source))):
        if yamlmini.lookup(tokens, ref) is None:
            add("error", "broken-ref", f"{{{ref}}} does not exist")

    def solid(value):
        for _ in range(5):
            m = re.match(r"^\{(.+)\}$", str(value or ""))
            if not m:
                break
            value = yamlmini.lookup(tokens, m.group(1))
        return value if isinstance(value, str) and C.HEX.match(value) else None

    for name, part in tokens.get("components", {}).items():
        if not isinstance(part, dict) or "disabled" in name:
            continue
        bg, fg = solid(part.get("backgroundColor")), solid(part.get("textColor"))
        if bg and fg and C.contrast(bg, fg) < 4.5:
            add("error", "contrast", f"{name}: {fg} on {bg} is {C.contrast(bg, fg):.2f}:1, needs 4.5:1")
    colors = tokens.get("colors", {})
    for mode, group in [("", colors)] + [(k + ".", v) for k, v in colors.items() if isinstance(v, dict)]:
        for bg, fg, need in (("background", "foreground", 4.5), ("surface", "foreground", 4.5), ("background", "muted-foreground", 4.5),
                             ("muted", "muted-foreground", 4.5), ("background", "ring", 3), ("surface", "border-strong", 3)):
            a, b = group.get(bg), group.get(fg)
            if isinstance(a, str) and isinstance(b, str) and C.HEX.match(a) and C.HEX.match(b) and C.contrast(a, b) < need:
                add("error", "contrast", f"{mode}{fg} on {mode}{bg} is {C.contrast(a, b):.2f}:1, needs {need}:1")
    titles = [ALIAS.get(h.lower(), h.lower()) for h in re.findall(r"(?m)^## +(?:\d+\. *)?(.+?)\s*$", body)]
    known = [t for t in titles if t in ORDER]
    if known != sorted(known, key=ORDER.index):
        add("warning", "section-order", "sections are not in the DESIGN.md order")
    for need in ("colors", "typography", "layout", "components", "do's and don'ts"):
        if need not in known:
            add("warning", "missing-section", f"section '{need}' is missing")
    low = body.lower()
    for rule, words in (("loading state", ("loading", "로딩", "불러오는")), ("empty state", ("empty", "빈 화면", "비었")),
                        ("error state", ("error", "오류", "실패")), ("focus", ("focus", "초점", "포커스"))):
        if not any(w in low for w in words):
            add("warning", "missing-state", f"nothing about {rule}")
    if T.has_hangul(body):
        if "keep-all" not in body:
            add("warning", "korean", "Korean text without a word-break: keep-all rule")
        for name, v in tokens.get("typography", {}).items():
            if not isinstance(v, dict):
                continue
            track, size = str(v.get("letterSpacing", "0")), re.match(r"[\d.]+", str(v.get("fontSize", "")))
            m = re.match(r"-?[\d.]+", track)
            if m:
                em = float(m.group()) / (1 if track.endswith("em") else float(size.group()) if size else 16)
                if em < -0.0301:
                    add("warning", "korean", f"typography.{name}: letter spacing {track} is too tight for Hangul")
    return found
