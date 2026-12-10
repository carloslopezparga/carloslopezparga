"""Render every profile card into ../assets.

    python scripts/build.py            # all cards
    python scripts/build.py hero now   # only some modules
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from cards import footer  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "assets"
# Every card of the page is now a 3D loop (scripts/motion.py, rendered with Motion Forge);
# what is still drawn here are the section headings, one per GitHub theme.
MODULES = {"headings": footer}


def main(only=None):
    OUT.mkdir(exist_ok=True)
    today = date.today()
    for key, mod in MODULES.items():
        if only and key not in only:
            continue
        res = mod.build(today)
        for name, svg in res.items():
            path = OUT / f"{name}.svg"
            svg.save(path)
            print(f"{name:18s} {path.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
