"""Small colour helpers; every foreground this tool emits is measured, not assumed."""
import colorsys
import re

HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
WORDS = {"sky blue": "#0369A1", "blue": "#2563EB", "navy": "#1E3A5F", "red": "#DC2626", "green": "#15803D",
         "teal": "#0F766E", "mint": "#0F766E", "pink": "#DB2777", "purple": "#7C3AED", "yellow": "#FACC15",
         "orange": "#C2410C", "brown": "#92400E", "black": "#111827", "gray": "#475569"}
SURFACES = {"cream": "#FBF7EF", "beige": "#F5EFE4"}


def solid(value, background):
    """Flatten rgba(...) over a background; hex passes through, anything else becomes empty."""
    value = (value or "").strip()
    if HEX.match(value):
        return value
    m = re.match(r"rgba?\(([^)]+)\)$", value)
    if not m:
        return ""
    parts = [float(x) for x in re.findall(r"[\d.]+", m.group(1))]
    return mix(background, to_hex(parts[:3]), parts[3] if len(parts) > 3 else 1)


def rgb(value):
    v = value.strip().lstrip("#")
    v = "".join(c * 2 for c in v) if len(v) == 3 else v
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(channels):
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in channels)


def luminance(value):
    parts = [c / 255 for c in rgb(value)]
    parts = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]


def contrast(a, b):
    x, y = luminance(a), luminance(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def saturation(value):
    parts = rgb(value)
    return (max(parts) - min(parts)) / 255


def mix(a, b, amount):
    """Move a toward b by amount (0-1)."""
    return to_hex(x + (y - x) * amount for x, y in zip(rgb(a), rgb(b)))


def readable(fg, backgrounds, target=4.5):
    """Return fg, moved only as far as needed to reach target on every background."""
    backgrounds = [backgrounds] if isinstance(backgrounds, str) else list(backgrounds)
    worst = lambda c: min(contrast(c, b) for b in backgrounds)
    if worst(fg) >= target:
        return fg.upper()
    options = []
    for pole in ("#000000", "#FFFFFF"):
        for step in range(1, 51):
            candidate = mix(fg, pole, step / 50)
            if worst(candidate) >= target:
                options.append((step, candidate))
                break
    if options:
        return min(options)[1]
    return max(("#000000", "#FFFFFF"), key=worst)


def on(background):
    """Text colour for a filled area: near-black or white, whichever reads better."""
    return max(("#FFFFFF", "#0F172A"), key=lambda c: contrast(c, background)) \
        if max(contrast("#FFFFFF", background), contrast("#0F172A", background)) >= 4.5 \
        else max(("#FFFFFF", "#000000"), key=lambda c: contrast(c, background))


def tint(value, lightness):
    """A pale version of the same hue. Mixing with white greys a deep colour; this keeps it clean."""
    h, _, s = colorsys.rgb_to_hls(*(int(solid(value, "#FFFFFF")[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    return "#" + "".join(f"{round(c * 255):02X}" for c in colorsys.hls_to_rgb(h, lightness, min(s, .55)))
