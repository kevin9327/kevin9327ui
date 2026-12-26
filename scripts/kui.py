#!/usr/bin/env python3
"""kevin9327ui command line. Python 3.9+, standard library only.

  design "<request>" [--out DIR]     request (Korean or English) -> DESIGN.md, tokens.css, preview.html
  find "<question>" [--domain|--stack]  UX rules, charts, icons, fonts, framework guidance
  screen <id or words> | --list      layout, states and rules for one app screen
  products [words]                   the 194 product types
  check <DESIGN.md>                  broken references, contrast, missing states, Korean type rules
"""
import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

from kuilib import check, designmd, engine, looks, preview, render, text as T  # noqa: E402

try:
    from kuilib import brand_cli  # noqa: E402  optional local add-on, see kuilib/__init__.py
except ImportError:
    brand_cli = None


def cmd_design(a):
    d = designmd.build(a.request, product=a.product, screens=a.screen.split(",") if a.screen else None, device=a.device,
                       density=a.density, motion=a.motion, variance=a.variance, primary=a.primary, mode=a.mode,
                       lang=a.lang, name=a.name, look=brand_cli.shape_of(a.ref) if a.ref else None, feel=a.look)
    doc = render.design_md(d)
    problems = [p for p in check.review(doc) if p["level"] == "error"]
    p = d["product"]
    info = {"product": p["name"], "product_from": p["matched"], "product_sure": p["sure"], "other_products": p["others"],
            "screens": [s["id"] for s in d["screens"]], "screens_assumed": d["assumed_screens"], "device": d["device"],
            "density": d["density"], "feel": d["direction"]["id"], "style": d["raw"]["style"]["name"], "mode": "dark" if d["dark"] else "light",
            "primary": d["tokens"]["colors"]["primary"], "fonts": [d["fonts"]["heading"], d["fonts"]["body"]],
            "not_understood": d["unknown"], "check_errors": problems}
    if a.out:
        out = Path(a.out)
        files = {out / "DESIGN.md": doc, out / "design" / "tokens.css": designmd.tokens_css(d), out / "design" / "preview.html": preview.html(d)}
        taken = [str(f) for f in files if f.exists()]
        if taken and not a.force:
            print("이미 있는 파일이라 쓰지 않았습니다 / not overwritten (use --force): " + ", ".join(taken), file=sys.stderr)
            return 3
        for path, content in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
        info["files"] = [str(f) for f in files]
    if a.json:
        print(json.dumps(info, ensure_ascii=False, indent=1))
        return 1 if problems else 0
    print(f"product : {p['name']} (from: {p['matched'] or '-'}; {'sure' if p['sure'] else 'GUESS - confirm or pass --product'})")
    if p["others"]:
        print("  other : " + " | ".join(p["others"]))
    print(f"screens : {', '.join(info['screens'])}{' (ASSUMED - pass --screen to change)' if d['assumed_screens'] else ''}")
    m = d["direction"]
    print(f"feel    : {m['ko']} / {m['en']} ({m['id']}; change with --look)")
    print(f"focus   : {m['signature'][0 if d['korean'] else 1]}")
    print(f"look    : {info['style']} / {info['mode']} / {info['primary']} / {' + '.join(info['fonts'])} / {d['device']} density {d['density']}")
    if d["swapped"]:
        print(f"note    : {d['swapped']} was replaced; it does not suit this screen or its users")
    if d["unknown"]:
        print("ignored : " + ", ".join(d["unknown"]) + "  <- words this tool did not understand")
    for f in info.get("files", []):
        print("wrote   : " + f)
    for x in problems:
        print(f"PROBLEM : {x['rule']} {x['message']}")
    if not a.out:
        print("\n" + doc)
    return 1 if problems else 0


def cmd_find(a):
    result, query = engine.find(a.question, a.domain, a.stack, a.limit)
    if a.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 0
    if result.get("error"):
        print("error: " + str(result["error"]), file=sys.stderr)
        return 1
    print(f"searched '{query or a.question}' in {result.get('stack') or result.get('domain')} -> {result['count']} result(s)")
    if not result["count"]:
        print("No match. Do not present this as a database answer. Try other words or --domain / --stack.")
        if result.get("suggestions"):
            print("close terms: " + ", ".join(result["suggestions"]))
        for sid, word in T.match_screens(a.question):
            print(f"see also: kui.py screen {sid}  (the screen spec for '{word}')")
        return 2
    for i, row in enumerate(result["results"], 1):
        print(f"\n[{i}]")
        for key, value in row.items():
            value = str(value).strip()
            if value:
                print(f"  {key}: {value if a.full or len(value) <= 420 else value[:420] + ' ...(--full)'}")
    return 0


def cmd_screen(a):
    if a.list or not a.what:
        for s in T.screens():
            print(f"{s['id']:<15} {s['ko']} / {s['en']}")
        return 0
    ids = [s["id"] for s in T.screens() if s["id"] == a.what] or [i for i, _ in T.match_screens(a.what)]
    if not ids:
        print("no such screen; run: kui.py screen --list", file=sys.stderr)
        return 2
    lang = "ko" if (a.lang or ("ko" if T.has_hangul(a.what) else "en")) == "ko" else "en"
    for s in (s for s in T.screens() if s["id"] in ids):
        print(f"## {s['ko']} / {s['en']} ({s['id']}, density {s['density']})")
        print("regions   : " + " -> ".join(s["regions"]) + "\ncomponents: " + ", ".join(s["components"]) + "\nstates    : " + ", ".join(s["states"]))
        for label, key in (("do", "do_"), ("don't", "dont_")):
            for line in s[key + lang]:
                print(f"{label:<10}: {line}")
        print()
    return 0


def cmd_products(a):
    words = " ".join(a.words)
    ko = T.products()
    names = engine.product_names()
    if words:
        names = [h[1] for h in T.match_products(words)] if T.has_hangul(words) else [n for n in names if words.lower() in n.lower()]
    for n in names:
        print(f"{n}  <- {', '.join((ko[n]['strong'] + ko[n]['weak'])[:6])}")
    return 0 if names else 2


def cmd_check(a):
    found = check.review(Path(a.file).read_text(encoding="utf-8"))
    if a.json:
        print(json.dumps(found, ensure_ascii=False, indent=1))
    else:
        for f in found:
            print(f"{f['level']:<8}{f['rule']:<17}{f['message']}")
        print(f"{sum(f['level'] == 'error' for f in found)} error(s), {sum(f['level'] == 'warning' for f in found)} warning(s)")
    return 1 if any(f["level"] == "error" for f in found) else 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="kui.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    dial = lambda v: int(v) if v.isdigit() and 1 <= int(v) <= 10 else (_ for _ in ()).throw(argparse.ArgumentTypeError("1-10"))
    d = s.add_parser("design")
    d.add_argument("request")
    d.add_argument("--out", help="project folder; writes DESIGN.md and design/")
    d.add_argument("--name")
    d.add_argument("--product", help="exact or partial product type, see: products")
    d.add_argument("--screen", help="comma-separated ids, see: screen --list")
    d.add_argument("--device", choices=["web", "mobile", "desktop", "kiosk"])
    d.add_argument("--primary", help="brand colour, e.g. #0F766E")
    d.add_argument("--mode", choices=["light", "dark"])
    d.add_argument("--look", choices=[x["id"] for x in looks.looks()], help="visual direction; chosen from the request when omitted")
    d.set_defaults(ref=None)
    for dial_name in ("density", "motion", "variance"):
        d.add_argument("--" + dial_name, type=dial, metavar="1-10")
    d.add_argument("--lang", choices=["ko", "en"])
    d.add_argument("--force", action="store_true")
    d.add_argument("--json", action="store_true")
    f = s.add_parser("find")
    f.add_argument("question")
    f.add_argument("--domain", choices=list(engine.core.CSV_CONFIG))
    f.add_argument("--stack", choices=engine.core.AVAILABLE_STACKS)
    f.add_argument("-n", "--limit", type=int, default=3)
    f.add_argument("--full", action="store_true")
    f.add_argument("--json", action="store_true")
    c = s.add_parser("screen")
    c.add_argument("what", nargs="?")
    c.add_argument("--list", action="store_true")
    c.add_argument("--lang", choices=["ko", "en"])
    r = s.add_parser("products")
    r.add_argument("words", nargs="*")
    k = s.add_parser("check")
    k.add_argument("file")
    k.add_argument("--json", action="store_true")
    commands = {"design": cmd_design, "find": cmd_find, "screen": cmd_screen, "products": cmd_products, "check": cmd_check}
    if brand_cli:
        commands["brand"] = brand_cli.register(s, d)
    a = p.parse_args(argv)
    if a.cmd == "find" and a.domain and a.stack:
        p.error("use --domain or --stack, not both")
    try:
        return commands[a.cmd](a)
    except (ValueError, FileNotFoundError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
