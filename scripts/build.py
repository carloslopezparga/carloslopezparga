"""Render every profile card into ../assets.

    python scripts/build.py            # all cards
    python scripts/build.py hero now   # only some modules
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from cards import feature, footer, hero, now, stack  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "assets"
# The hero, the project cards, the motion lab and the footer are animated WebP rendered in 3D
# (scripts/motion.py); hero.py and footer.py still draw their static SVG twins.
MODULES = {"hero": hero, "now": now, "feature": feature, "stack": stack, "footer": footer}


def main(only=None):
    OUT.mkdir(exist_ok=True)
    today = date.today()
    for key, mod in MODULES.items():
        if only and key not in only:
            continue
        res = mod.build(today) if mod is not hero else {"hero": mod.build()}
        for name, svg in res.items():
            path = OUT / f"{name}.svg"
            svg.save(path)
            print(f"{name:18s} {path.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
