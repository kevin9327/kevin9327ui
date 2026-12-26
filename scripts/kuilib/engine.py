"""Bridge to the vendored ui-ux-pro-max engine. The engine itself is never edited."""
import csv
import re
import sys
from functools import lru_cache

from . import UUPM, text as T

sys.path.insert(0, str(UUPM / "scripts"))
sys.dont_write_bytecode = True
import core  # noqa: E402
import design_system as ds  # noqa: E402

GENERIC_EN = ("dashboard", "admin", "back office", "monitoring", "control room", "factory", "manufacturing",
              "inspection", "equipment", "machine vision", "production line")

NAME_NOISE = {"tool", "tools", "platform", "service", "services", "general", "management", "system", "personal", "with",
              "page", "landing", "screen", "website", "mode", "design", "clean", "modern", "simple", "minimal"}


@lru_cache(maxsize=None)
def rows(name):
    with open(UUPM / "data" / name, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def product_names():
    return [r["Product Type"] for r in rows("products.csv")]


def resolve_product(text, override=None):
    """Pick the product type and say how sure we are, so the agent can overrule it."""
    names = product_names()
    if override:
        exact = [n for n in names if n.lower() == override.lower()]
        close = exact or [n for n in names if override.lower() in n.lower()]
        if not close and T.has_hangul(override):
            close = [h[1] for h in T.match_products(override)][:1]
        if not close:
            raise ValueError(f"unknown product type: {override}")
        return {"name": close[0], "matched": override, "sure": True, "others": close[1:4]}
    hits = T.match_products(text)
    if hits:
        generic = hits[0][3]
        return {"name": hits[0][1], "matched": hits[0][2], "sure": not generic, "others": [h[1] for h in hits[1:4]]}
    query = T.translate(text)["english"] if T.has_hangul(text) else text
    lowered = query.lower()
    found = core.search(query, "product", 4).get("results", []) if query.strip() else []
    if found and not T.has_hangul(text):
        return {"name": found[0]["Product Type"], "matched": query, "sure": True,
                "others": [f["Product Type"] for f in found[1:4]]}
    if any(g in lowered for g in GENERIC_EN):
        return {"name": "Analytics Dashboard", "matched": "dashboard", "sure": False, "others": []}
    words = {w for w in re.findall(r"[a-z]{4,}", lowered) if w not in NAME_NOISE}
    named = [(len(words & set(re.findall(r"[a-z]{4,}", n.lower()))), n) for n in product_names()]
    named = [n for score, n in sorted(named, key=lambda x: -x[0]) if score]
    if named:
        return {"name": named[0], "matched": " ".join(sorted(words & set(re.findall(r"[a-z]{4,}", named[0].lower())))),
                "sure": False, "others": named[1:4]}
    return {"name": "SaaS (General)", "matched": None, "sure": False, "others": []}


def generate(product, query, **options):
    """Run the upstream generator with the product type fixed to our choice."""
    row = next(r for r in rows("products.csv") if r["Product Type"] == product)
    original = ds.search

    def search(q, domain=None, *args, **kwargs):
        if domain == "product":
            return {"domain": "product", "query": q, "file": "products.csv", "count": 1, "results": [row]}
        return original(q, domain, *args, **kwargs)

    ds.search = search
    try:
        return ds.DesignSystemGenerator().generate(f"{product} {query}".strip(), **options)
    finally:
        ds.search = original


def style_row(style_id):
    return next((r for r in rows("styles.csv") if r["Style ID"] == style_id), {})


@lru_cache(maxsize=None)
def _display_fonts():
    return {r["Family"] for r in rows("google-fonts.csv")
            if r["Category"] in ("Display", "Handwriting") or "Display" in r["Classifications"]}


def is_display_font(family):
    return family in _display_fonts()


def find(text, domain=None, stack=None, limit=3):
    query = T.translate(text)["english"] if T.has_hangul(text) else text
    if T.has_hangul(text) and (domain in ("product", "color") or not (query or domain or stack)):
        names = [h[1] for h in T.match_products(text)[:1]]
        query = " ".join(names + [query]).strip()
    if not query:
        return {"error": None, "count": 0, "results": [], "query": text, "file": "-", "domain": domain}, query
    result = core.search_stack(query, stack, limit) if stack else core.search(query, domain, limit)
    return result, query
