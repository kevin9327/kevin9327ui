"""The visual direction: what the screen should feel like and the one thing people will remember."""
import json
import re
from functools import lru_cache

from . import DATA

# These upstream styles describe rules or a neutral base, not an appearance, so the look decides surfaces and corners.
PLAIN = {"minimalism-and-swiss-style", "accessible-and-ethical", "inclusive-design", "flat-design", "soft-ui-evolution",
         "minimal-and-direct", "trust-and-authority", "vibrant-and-block-based", "claymorphism", "organic-biophilic",
         "data-dense-dashboard", "motion-driven", "glassmorphism", "neumorphism", "dark-mode-oled", "liquid-glass", "aurora-ui"}


@lru_cache(maxsize=None)
def looks():
    return json.loads((DATA / "looks.json").read_text(encoding="utf-8"))


def pick(product, request, work_tool=False, override=None):
    items = looks()
    if override:
        hit = next((x for x in items if override.lower() in (x["id"], x["ko"], x["en"].lower())), None)
        if not hit:
            raise ValueError("unknown look: " + override + " (" + ", ".join(x["id"] for x in items) + ")")
        return hit
    if work_tool:
        return next(x for x in items if x["id"] == "control-room")
    for key, text in (("words", request), ("match", product)):
        hit = next((x for x in items if x[key] and re.search(x[key], text, re.I)), None)
        if hit:
            return hit
    return items[-1]
