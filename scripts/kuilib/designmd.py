"""Compose DESIGN.md and tokens.css from the engine result, screen rules and Korean type rules."""
import json
import re
from functools import lru_cache

from . import DATA, color as C, engine as E, looks as K, text as T

DECORATIVE = {"Black Han Sans", "Do Hyeon", "Jua", "Gugi", "Dongle", "Gaegu", "Hi Melody", "Gamja Flower", "Sunflower"}
FORMAL = ("Government", "Public Service", "Banking", "Legal", "Insurance", "Medical", "Healthcare", "Pharmacy",
          "Patient", "Telemedicine", "Grant", "Emergency", "Senior", "E-signature", "Dental")
SQUARE = ("brutal", "e-ink", "terminal", "bauhaus", "pixel", "cyberpunk", "hud", "editorial", "monochrome", "swiss",
          "vaporwave", "chromatic", "exaggerated", "retro", "kinetic")
ROUND = ("clay", "organic", "bento", "spatial", "liquid", "biomimetic", "tactile", "neumorphism", "nature")
# Styles that hide edges or text; wrong for shared screens and for people with low vision.
LOW_CONTRAST = {"neumorphism", "neumorphism-mobile", "glassmorphism", "liquid-glass", "aurora-ui", "spatial-ui-visionos",
                "soft-ui-evolution", "claymorphism", "claymorphism-mobile", "gradient-mesh-aurora-evolved"}
# Storefront styles the product type brings along even when the request is a back-office screen.
SHOWY = LOW_CONTRAST | {"vibrant-and-block-based", "motion-driven", "exaggerated-minimalism", "neubrutalism"}
# What the user says about the mood beats the product type's usual style. First match wins.
MOODS = tuple((re.compile(p), s) for p, s in (
    (r"cyberpunk|\bneon\b", "cyberpunk-ui"), (r"liquid glass", "liquid-glass"), (r"glassmorphism", "glassmorphism"),
    (r"neumorphism", "neumorphism"), (r"claymorphism", "claymorphism"), (r"neu?o?-?brutalis", "neubrutalism"),
    (r"brutalis", "brutalism"), (r"\bbento\b", "bento-box-grid"), (r"pixel art", "pixel-art"), (r"\bbauhaus\b", "bauhaus"),
    (r"\bmemphis\b", "memphis-design"), (r"\by2k\b", "y2k-aesthetic"), (r"vaporwave", "vaporwave"), (r"skeuomorph", "skeuomorphism"),
    (r"hand-drawn|\bsketch(y| style)", "anti-polish-raw-aesthetic"), (r"paper (texture|look|style)", "e-ink-paper"),
    (r"\beditorial\b|magazine (style|look|layout)", "editorial-grid-magazine"), (r"material you", "material-you-md3-mobile"),
    (r"sci-fi|futuristic", "hud-sci-fi-fui"), (r"\bretro\b|\bvintage\b", "vintage-analog-retro-film"),
    (r"organic nat|organic nature|\bearthy\b", "nature-distilled"), (r"flat design", "flat-design"),
    (r"\bcute\b|\bplayful\b", "claymorphism"), (r"\b(minimal|minimalist|clean|simple|swiss)\b", "minimalism-and-swiss-style")))
SHADOWS = {
    "none": ("none", "none", "none"),
    "soft": ("0 1px 2px rgba(15,23,42,.06)", "0 4px 12px rgba(15,23,42,.08)", "0 16px 40px rgba(15,23,42,.14)"),
    "hard": ("2px 2px 0 {ink}", "4px 4px 0 {ink}", "6px 6px 0 {ink}"),
    "glow": ("0 0 0 1px {primary}", "0 0 16px -4px {primary}", "0 0 32px -6px {primary}"),
    "raised": ("inset 0 1px 0 rgba(255,255,255,.5)", "0 6px 16px rgba(15,23,42,.12)", "0 14px 32px rgba(15,23,42,.18)"),
}


@lru_cache(maxsize=None)
def ko_fonts():
    return json.loads((DATA / "ko-fonts.json").read_text(encoding="utf-8"))


def pick_ko_fonts(product, query, style):
    words = set(re.findall(r"[a-z0-9-]+", f"{product} {query}".lower())) | set(style.split("-"))
    asked = set(re.findall(r"[a-z0-9-]+", query.lower()))
    scored = [(sum((2 if t in asked else 1) for t in f["tags"] if t in words or t.rstrip("s") in words), -i, f)
              for i, f in enumerate(ko_fonts())]
    best = max(scored, key=lambda s: (s[0], s[1]))
    return best[2] if best[0] else ko_fonts()[0]


CDN = {
    "Pretendard Variable": "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css",
    "SUIT Variable": "https://cdn.jsdelivr.net/gh/sun-typeface/SUIT@2/fonts/variable/woff2/SUIT-Variable.css",
    "Wanted Sans Variable": "https://cdn.jsdelivr.net/gh/wanteddev/wanted-sans@v1.0.3/packages/wanted-sans/fonts/webfonts/variable/split/WantedSansVariable.min.css",
}


def font_links(families):
    links = [CDN[f] for f in dict.fromkeys(families) if f in CDN]
    google = {r["Family"]: r for r in E.rows("google-fonts.csv")}
    parts = []
    for family in dict.fromkeys(families):
        if family in CDN or family not in google:
            continue
        have = set(re.findall(r"(?<!\d)([1-9]00)(?!\d)", google[family]["Styles"]))
        weights = [w for w in ("400", "500", "600", "700") if w in have] or sorted(have)[:1]
        spec = f":wght@{';'.join(weights)}" if weights and weights != ["400"] else ""
        parts.append("family=" + family.replace(" ", "+") + spec)
    if parts:
        links.append("https://fonts.googleapis.com/css2?" + "&".join(parts) + "&display=swap")
    return links


def shape(style_id, density):
    row = E.style_row(style_id)
    variables = row.get("Design System Variables", "")
    m = re.search(r"--(?:border-radius|card-radius|radius-card|organic-radius|window-radius|radius)\s*:\s*(\d+)px", variables)
    if any(k in style_id for k in SQUARE):
        radius = int(m.group(1)) if m else 0
    elif m and style_id != "minimalism-and-swiss-style":
        radius = int(m.group(1))
    else:
        radius = 20 if any(k in style_id for k in ROUND) else 8
    if density >= 8:
        radius = min(radius, 8)
    radius = min(radius, 24)
    if any(k in style_id for k in ("neubrutal", "neo-brutal", "bauhaus")):
        kind = "hard"
    elif any(k in style_id for k in ("minimal", "flat", "swiss", "e-ink", "monochrome", "terminal", "editorial", "brutal", "data-dense")):
        kind = "none"
    elif any(k in style_id for k in ("cyber", "hud", "retro-futur", "vapor", "chromatic")):
        kind = "glow"
    elif any(k in style_id for k in ("clay", "neumorphism", "skeuo", "tactile")):
        kind = "raised"
    else:
        kind = "soft"
    return radius, kind


def palette(raw, dark, primary=None, surface=None):
    """Full role set for one mode with contrast enforced on every pair we hand out."""
    bg = (surface if surface and not dark else raw["background"]) or ("#0F172A" if dark else "#F8FAFC")
    raw = {k: C.solid(v, bg) for k, v in raw.items()}
    card = raw.get("card") or ("#111827" if dark else "#FFFFFF")
    muted = raw.get("muted") or C.mix(bg, "#FFFFFF" if dark else "#000000", .05)
    if not dark and (surface or C.saturation(bg) > .04):
        muted = C.mix(bg, "#000000", .05)  # a cool grey on a cream page looks dirty
    main = primary or raw["primary"]
    if dark and C.contrast(main, bg) < 3:
        # A lifted slate looks like a disabled button, so colourless primaries hand over to the accent.
        vivid = C.saturation(main) < .25 and C.contrast(raw["accent"], bg) >= 3
        main = raw["accent"] if vivid else C.readable(main, [bg, card], 4.5)
    deepened = not dark and not primary and 3 <= C.contrast("#FFFFFF", main) < 4.5
    if deepened:
        main = C.readable(main, "#FFFFFF")  # a slightly deeper fill lets the label be white
    if surface == "#FFFFFF" and not dark:
        muted = C.mix("#FFFFFF", C.mix(main, "#64748B", .55), .08)  # grey with a hint of the main colour
    areas = [bg, card, muted]
    toward = "#FFFFFF" if dark else "#000000"
    p = {"primary": main.upper()}
    given = raw.get("on_primary")
    p["on-primary"] = "#FFFFFF" if deepened else given.upper() if given and not primary and C.contrast(given, main) >= 4.5 else C.on(main)
    for name, amount in (("primary-hover", .1), ("primary-pressed", .2)):
        shade = C.mix(main, "#000000" if C.luminance(p["on-primary"]) > .5 else "#FFFFFF", amount)
        p[name] = shade
    p["secondary"] = raw["secondary"].upper()
    p["on-secondary"] = C.readable(raw.get("on_secondary") or C.on(raw["secondary"]), raw["secondary"])
    p["accent"] = raw["accent"].upper()
    p["on-accent"] = C.readable(raw.get("on_accent") or C.on(raw["accent"]), raw["accent"])
    p.update({"background": bg.upper(), "surface": card.upper(), "muted": muted.upper()})
    p["primary-soft"] = C.mix(bg, main, .24) if dark else C.tint(main, .93)
    p["on-primary-soft"] = C.readable(C.mix(main, toward, .3), p["primary-soft"], 5.5)
    ink = raw["foreground"]
    if not dark and primary and C.saturation(ink) > .1:
        ink = C.mix("#0F172A", main, .15)  # the product's own tinted ink would fight a colour the user chose
    elif not dark and C.saturation(ink) > .25:
        ink = C.mix(ink, "#0F172A", .65)  # keep a hint of the hue without tinting every paragraph
    p["foreground"] = C.readable(ink, areas, 7)
    p["muted-foreground"] = C.readable(raw.get("muted_foreground") or p["foreground"], areas)
    p["link"] = C.readable(main, areas)
    p["border"] = ((None if surface and not dark else raw.get("border")) or C.mix(bg, toward, .12)).upper()
    p["border-strong"] = C.readable(p["border"], [bg, card], 3)
    p["ring"] = C.readable(main if primary else (raw.get("ring") or main), [bg, card], 3)
    base = {"success": "#15803D", "warning": "#B45309", "error": raw.get("destructive") or "#DC2626", "info": "#1D4ED8"}
    for name, value in base.items():
        value = C.readable(value, [bg, card]) if dark else value.upper()
        p[name] = value
        p["on-" + name] = C.on(value)
        soft = C.mix(card, value, .14 if not dark else .22)
        p[name + "-soft"] = soft
        p["on-" + name + "-soft"] = C.readable(value, soft)
    p["disabled"] = C.mix(muted, toward, .06)
    p["on-disabled"] = C.mix(p["muted-foreground"], muted, .35)
    return p


def alternate(raw, dark):
    """The other mode, using the engine's own derivation for surfaces."""
    title = {"primary": "Primary", "secondary": "Secondary", "accent": "Accent", "background": "Background",
             "foreground": "Foreground", "card": "Card", "muted": "Muted", "muted_foreground": "Muted Foreground",
             "border": "Border", "destructive": "Destructive", "ring": "Ring", "on_primary": "On Primary",
             "on_secondary": "On Secondary", "on_accent": "On Accent"}
    row = {v: raw.get(k, "") for k, v in title.items()}
    row = (E.ds._derive_light_palette if dark else E.ds._derive_dark_palette)(row)
    return {k: row.get(v, "") for k, v in title.items()}


def type_scale(device, density, korean, fonts, look):
    if device == "kiosk":
        sizes = dict(display=72, h1=56, h2=44, h3=36, **{"body-lg": 32, "body": 28, "body-sm": 24, "label": 32, "caption": 22})
    elif density >= 8:
        sizes = dict(display=32, h1=24, h2=20, h3=16, **{"body-lg": 16, "body": 14, "body-sm": 13, "label": 14, "caption": 12})
    elif device == "mobile":
        sizes = dict(display=32, h1=26, h2=22, h3=18, **{"body-lg": 18, "body": 16, "body-sm": 14, "label": 16, "caption": 13})
    else:
        sizes = dict(display=56, h1=40, h2=30, h3=22, **{"body-lg": 18, "body": 16, "body-sm": 14, "label": 15, "caption": 13})
    out = {}
    for name, size in sizes.items():
        heading = name in ("display", "h1", "h2", "h3")
        plain = heading and size < 24 and fonts["heading"] in DECORATIVE  # thick strokes close up at small sizes
        tracking = 0.0
        if heading and size >= 24:
            tracking = max(look.get("tracking", -0.02), -0.02) if korean else look.get("tracking", -0.02)
        height = ({"display": 1.25, "h1": 1.3, "h2": 1.35, "h3": 1.4} if korean else
                  {"display": 1.1, "h1": 1.15, "h2": 1.2, "h3": 1.3}).get(name)
        if height is None:
            height = {"label": 1.3, "caption": 1.5}.get(name, (1.5 if density >= 8 else 1.65) if korean else 1.5)
        out[name] = {"fontFamily": fonts["heading"] if heading and not plain else fonts["body"], "fontSize": f"{size}px",
                     "fontWeight": 700 if plain else fonts["weight"] if heading else (600 if name == "label" else 400),
                     "lineHeight": height, "letterSpacing": f"{tracking:g}em"}
    out["number"] = dict(out["body"], fontWeight=600, fontFeature='"tnum" 1')
    return out


def spacing(device, density):
    names = ("xxs", "xs", "sm", "md", "lg", "xl", "xxl", "section")
    if device == "kiosk":
        values = (8, 16, 24, 32, 48, 64, 80, 96)
    elif density >= 8:
        values = (2, 4, 8, 12, 16, 24, 32, 40)
    elif density >= 4:
        values = (4, 8, 12, 16, 24, 32, 48, 72)
    else:
        values = (4, 8, 16, 24, 32, 48, 64, 112)
    return dict(zip(names, (f"{v}px" for v in values)))


def components(device, density, filled=False):
    height = {"kiosk": "96px"}.get(device, "36px" if density >= 8 and device != "mobile" else "48px")
    pad = {"kiosk": "24px 40px"}.get(device, "8px 14px" if height == "36px" else "12px 20px")
    c = lambda b, t, ty="label", r="md", **k: dict(
        backgroundColor=f"{{colors.{b}}}", textColor=f"{{colors.{t}}}", typography=f"{{typography.{ty}}}",
        rounded=f"{{rounded.{r}}}", **k)
    button = dict(height=height, padding=pad)
    out = {
        "button-primary": c("primary", "on-primary", **button),
        "button-primary-hover": c("primary-hover", "on-primary", **button),
        "button-primary-pressed": c("primary-pressed", "on-primary", **button),
        "button-primary-disabled": c("disabled", "on-disabled", **button),
        "button-secondary": c("muted" if filled else "surface", "foreground", **button),
        "button-secondary-hover": c("primary-soft" if filled else "muted", "on-primary-soft" if filled else "foreground", **button),
        "choice": c("muted" if filled else "surface", "foreground", **button),
        "choice-selected": c("primary", "on-primary", **button),
        "tile": c("muted" if filled else "surface", "foreground", "label", "lg", padding="{spacing.md}"),
        "tile-selected": c("primary-soft", "on-primary-soft", "label", "lg", padding="{spacing.md}"),
        "button-destructive": c("error", "on-error", **button),
        "text-input": c("surface", "foreground", "body", height=height, padding="0 14px"),
        "text-input-error": c("surface", "foreground", "body", height=height, padding="0 14px"),
        "card": c("surface", "foreground", "body", "lg", padding="{spacing.lg}"),
        "nav-item": c("background", "muted-foreground", height=height),
        "nav-item-active": c("muted", "foreground", height=height),
        "table-header": c("muted", "muted-foreground", "caption", "sm", padding="8px 12px"),
        "table-row": c("surface", "foreground", "body-sm", "sm", height="36px" if density >= 8 else "52px"),
        "table-row-selected": c("info-soft", "on-info-soft", "body-sm", "sm"),
        "dialog": c("surface", "foreground", "body", "lg", padding="{spacing.lg}"),
        "toast": c("foreground", "background", "body-sm", "md", padding="12px 16px"),
        "link": c("background", "link", "body", "sm"),
    }
    for name in ("success", "warning", "error", "info"):
        out["badge-" + name] = c(name + "-soft", "on-" + name + "-soft", "caption", "full", padding="2px 10px")
    if device == "kiosk":
        out["choice-card"] = c("surface", "foreground", "h3", "lg", height="200px", padding="{spacing.lg}")
        out["choice-card-selected"] = c("primary", "on-primary", "h3", "lg", height="200px", padding="{spacing.lg}")
    return out


DEFAULT_SCREENS = (
    (("Dashboard", "CRM", "Inventory"), ("dashboard", "list-table", "detail", "settings")),
    (("Kiosk",), ("kiosk-idle", "kiosk-step", "error-page")),
    (("Chat", "Chatbot"), ("chat", "home-mobile", "settings")),
    (("E-commerce", "Marketplace", "Classifieds", "Auction"), ("catalog", "detail", "cart", "checkout")),
    (("Wedding",), ("landing",)),
    (("Productivity",), ("list-table", "detail", "form", "settings")),
    (("Clinic", "Booking", "Beauty", "Hotel", "Dental", "Veterinary"), ("booking", "detail", "profile")),
)


OFFICE = re.compile(r"시스템|프로그램|사내|업무|\b(internal|back ?office|system|software)\b", re.I)


def default_screens(product, device, health, request=""):
    if device == "kiosk":
        return ["kiosk-idle", "kiosk-step"] + (["kiosk-measure", "report"] if health else ["checkout", "error-page"])
    for words, ids in DEFAULT_SCREENS:
        if any(w in product for w in words):
            return list(ids)
    if device != "mobile" and (OFFICE.search(request) or re.search(r"관리\s*$", request)):
        return ["list-table", "detail", "form"]
    if device == "mobile" or re.search(r"\b(App|Tracker|Game|Timer|Reminder|Tool)\b", product):
        return ["home-mobile", "detail", "profile", "settings"]
    return ["landing"]


def build(request, product=None, screens=None, device=None, density=None, motion=None, variance=None,
          primary=None, mode=None, lang=None, name=None, look=None, feel=None):
    korean = (lang == "ko") if lang else T.has_hangul(request)
    words = T.translate(request) if T.has_hangul(request) else {"english": request, "groups": {}, "unknown": []}
    chosen = E.resolve_product(request, product)
    device = device or T.match_device(request)
    known = {s["id"]: s for s in T.screens()}
    named = [s for s, _ in T.match_screens(request)]
    assumed = False
    if screens:
        bad = [s for s in screens if s not in known]
        if bad:
            raise ValueError(f"unknown screen id: {', '.join(bad)} (see: kui.py screen --list)")
        ids = list(screens)
    elif named and named != ["kiosk-step"]:  # "키오스크" alone names the device, not one screen
        ids = named
    else:
        ids, assumed = default_screens(chosen["name"], device, bool(re.search("Health|Medical|Fitness", chosen["name"])), request), True
    if not device:
        shells = {known[i]["shell"] for i in ids}
        device = "kiosk" if "kiosk" in shells else "mobile" if shells <= {"mobile", "chat"} else "web"
    screen_rows = [known[i] for i in ids]
    density = density or (3 if device == "kiosk" else min(screen_rows[0]["density"], 6) if device == "mobile"
                          else screen_rows[0]["density"])
    query = words["english"]
    if mode:
        query = re.sub(r"\b(dark|light) mode\b", "", query) + f" {mode} mode"
    raw = E.generate(chosen["name"], query, density=density if density >= 7 else None, motion=motion, variance=variance)
    swapped = None
    work_tool = device in ("web", "desktop") and screen_rows[0]["density"] >= 7
    mood = " ".join(words["groups"].get("mood", [])) if T.has_hangul(request) else request.lower()
    asked_style = next((s for pattern, s in MOODS if pattern.search(mood)), None)

    def restyle(style_id):
        row = E.style_row(style_id)
        raw["style"] = dict(raw["style"], id=row["Style ID"], name=row["Style Category"], keywords=row["Keywords"])

    if asked_style:
        restyle(asked_style)
    careful = device == "kiosk" or re.search(r"\b(elderly|accessib\w*|screen reader)\b", f"{query} {request}".lower())
    if careful and raw["style"]["id"] in LOW_CONTRAST:
        swapped = raw["style"]["name"]
        restyle("accessible-and-ethical")
    elif work_tool and raw["style"]["id"] in SHOWY and not asked_style:
        swapped = raw["style"]["name"]
        restyle("data-dense-dashboard")
    direction = K.pick(chosen["name"], request, work_tool, feel)
    plain = raw["style"]["id"] in K.PLAIN and raw["style"]["id"] != asked_style
    raw_dark = raw["color_mode"] == "dark"
    night_style = raw["style"]["id"] == asked_style and asked_style in ("cyberpunk-ui", "hud-sci-fi-fui", "vaporwave")
    wants_light = mode == "light" or "light mode" in query
    dark = raw_dark or bool(night_style and not wants_light)
    hues = words["groups"].get("color", [])
    if not T.has_hangul(request):
        hues = [w for w in list(C.WORDS) + list(C.SURFACES) if re.search(rf"\b{w}\b", request.lower())]
    asked = next((C.WORDS[h] for h in hues if h in C.WORDS), None)
    surface = next((C.SURFACES[h] for h in hues if h in C.SURFACES), None)
    if primary and not C.HEX.match(primary):
        raise ValueError("--primary needs a hex colour such as #0F766E")
    primary = primary or asked
    if work_tool and not surface:
        surface = "#F8FAFC"  # tools are looked at all day; keep the page neutral and let status colours speak
    page = raw["colors"]["background"]
    pale = plain and not surface and C.luminance(page) > .5  # some products are dark by nature; leave those alone
    if pale and direction["page"] == "white":
        surface = "#FFFFFF"
    elif pale and C.saturation(page) > .12:
        surface = C.mix(page, "#FFFFFF", .6)  # a page-wide tint this strong tires the eye
    light_raw, dark_raw = (alternate(raw["colors"], True), raw["colors"]) if raw_dark else (raw["colors"], alternate(raw["colors"], False))
    light, night = palette(light_raw, False, primary, surface), palette(dark_raw, True, primary)
    radius, kind = shape(raw["style"]["id"], density)
    filled = direction["fill"] == "filled" if plain else kind not in ("hard", "none")
    if plain:
        radius = min(direction["radius"], 8) if density >= 8 else direction["radius"]
        kind = "soft" if filled else "none"
    look = look or {}  # optional {"name", "radius", "tracking", "weight"} from an add-on
    radius = look.get("radius", radius)
    if korean:
        pair = pick_ko_fonts(chosen["name"], query, raw["style"]["id"])
        if pair["id"] == "public" and direction["id"] != "clear-service":
            pair = ko_fonts()[0]
        fonts = {"heading": pair["heading"], "body": pair["body"], "mono": pair["mono"],
                 "weight": pair["headingWeight"], "why": pair["ko"]}
    else:
        heading, body = raw["typography"]["heading"], raw["typography"]["body"]
        if E.is_display_font(body):
            heading, body = body, (heading if not E.is_display_font(heading) else "Inter")
        fonts = {"heading": heading, "body": body, "mono": "JetBrains Mono",
                 "weight": look.get("weight", 700), "why": raw["typography"]["mood"]}
    tokens = {
        "colors": dict(night if dark else light), "typography": type_scale(device, density, korean, fonts, look),
        "rounded": {"none": "0px", "sm": f"{round(radius / 2)}px", "md": f"{radius}px", "lg": f"{round(radius * 1.5)}px",
                    "full": "9999px"},
        "spacing": spacing(device, density),
        "motion": {"fast": (120, "ease-out"), "base": (200, "cubic-bezier(0.2, 0, 0, 1)"), "slow": (320, "cubic-bezier(0.2, 0, 0, 1)")},
        "components": components(device, density, filled),
    }
    return {"request": request, "name": name or " ".join(request.split())[:40], "korean": korean, "product": chosen,
            "screens": screen_rows, "assumed_screens": assumed, "device": device, "density": density, "raw": raw,
            "dark": dark, "light": light, "night": night, "tokens": tokens, "radius": radius, "shadow": kind, "filled": filled, "plain": plain, "direction": direction,
            "fonts": fonts, "links": font_links([fonts["heading"], fonts["body"], fonts["mono"]]),
            "unknown": words["unknown"], "ref": look.get("name"), "swapped": swapped, "primary_from": "user" if primary else "product"}


def shadows(d, colors):
    return [s.format(ink=colors["foreground"], primary=colors["primary"]) for s in SHADOWS[d["shadow"]]]


def stack(family, korean):
    tail = "'Apple SD Gothic Neo', 'Malgun Gothic', system-ui, sans-serif" if korean else "system-ui, sans-serif"
    return f"'{family}', {tail}"


def surfaces(d, colors):
    """How boxes are drawn: by fill and space, or by a line."""
    if not d["filled"]:
        return {"fill-control": "surface", "line-control": "border-strong", "fill-card": "surface", "line-card": "border", "fill-nested": "surface"}
    same = colors["background"] == colors["surface"]
    return {"fill-control": "muted", "line-control": None, "fill-card": "muted" if same else "surface", "line-card": None,
            "fill-nested": "surface" if same else "muted"}


def tokens_css(d):
    def block(colors):
        lines = [f"  --color-{k}: {v};" for k, v in colors.items()]
        lines += [f"  --{k}: {f'var(--color-{v})' if v else 'transparent'};" for k, v in surfaces(d, colors).items()]
        return lines + [f"  --shadow-{i}: {s};" for i, s in enumerate(shadows(d, colors), 1)]
    t, k = d["tokens"], d["korean"]
    first, second = (d["night"], d["light"]) if d["dark"] else (d["light"], d["night"])
    out = [f"@import url('{link}');" for link in d["links"]] + ["", ":root {", f"  color-scheme: {'dark' if d['dark'] else 'light'};"]
    out += block(first)
    out += [f"  --font-heading: {stack(d['fonts']['heading'], k)};", f"  --font-body: {stack(d['fonts']['body'], k)};",
            f"  --font-mono: '{d['fonts']['mono']}', ui-monospace, monospace;"]
    for name, v in t["typography"].items():
        out += [f"  --text-{name}: {v['fontSize']};", f"  --leading-{name}: {v['lineHeight']};", f"  --weight-{name}: {v['fontWeight']};"]
        if name in ("display", "h1", "h2", "h3"):
            out.append(f"  --font-{name}: var(--font-{'heading' if v['fontFamily'] == d['fonts']['heading'] else 'body'});")
        if v["letterSpacing"] != "0em":
            out.append(f"  --tracking-{name}: {v['letterSpacing']};")
    out += [f"  --radius-{n}: {v};" for n, v in t["rounded"].items()] + [f"  --space-{n}: {v};" for n, v in t["spacing"].items()]
    out += [f"  --motion-{n}: {ms}ms {ease};" for n, (ms, ease) in t["motion"].items()] + ["}", ""]
    out += [f"[data-theme=\"{'light' if d['dark'] else 'dark'}\"] {{", f"  color-scheme: {'light' if d['dark'] else 'dark'};"] + block(second) + ["}", ""]
    out += ["body { background: var(--color-background); color: var(--color-foreground); font: var(--weight-body) var(--text-body)/var(--leading-body) var(--font-body); }"]
    if k:
        out += [":lang(ko) { word-break: keep-all; overflow-wrap: anywhere; font-style: normal; }"]
    out += [":focus-visible { outline: 3px solid var(--color-ring); outline-offset: 2px; }",
            ".tabular { font-variant-numeric: tabular-nums; }",
            "@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; } }", ""]
    return "\n".join(out)
