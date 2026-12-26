"""kevin9327ui: Korean-aware layer over the vendored ui-ux-pro-max engine."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
UUPM = ROOT / "vendor" / "uupm"
BRANDS = ROOT / "brands"

# Optional local add-on. It is not part of the repository; without it everything else works the same.
if (BRANDS / "addon").is_dir():
    __path__.append(str(BRANDS / "addon"))
