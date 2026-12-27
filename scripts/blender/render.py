"""Render a scene of the profile with Blender's Cycles (path tracing, on the CPU).

    pip install -r scripts/blender/requirements.txt
    python scripts/blender/render.py line --preview                 # 3 quick frames, to look at
    python scripts/blender/render.py line --theme both              # the whole loop
    python scripts/blender/render.py line --theme dark --part 2/8   # one slice of it, for a render farm

Frames are transparent PNGs in out/<scene>-<theme>/. `scripts/blender/pack.py`
turns them into the animated WebP and the still frame the README uses.
"""
from __future__ import annotations

import argparse
import importlib
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from studio import Studio  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--theme", choices=["dark", "light", "both"], default="both")
    ap.add_argument("--part", default="1/1", help="slice of the frames to render, e.g. 2/8")
    ap.add_argument("--frames", help="only these frames, e.g. 0,12,24")
    ap.add_argument("--samples", type=int, default=48)
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--preview", action="store_true", help="three frames, half size, few samples")
    ap.add_argument("--out", type=Path, default=HERE.parent.parent / "out")
    a = ap.parse_args()

    mod = importlib.import_module(f"scenes.{a.scene}")
    n = mod.FRAMES
    if a.frames:
        todo = [int(x) for x in a.frames.split(",")]
    elif a.preview:
        todo = [0, n // 3, 2 * n // 3]
    else:
        k, parts = map(int, a.part.split("/"))
        todo = list(range(n))[k - 1::parts]
    if a.preview:
        a.samples, a.scale = min(a.samples, 16), min(a.scale, 0.5)

    for theme in ["dark", "light"] if a.theme == "both" else [a.theme]:
        st = Studio(theme)
        pose = mod.build(st)
        st.fit(pose, mod.SIZE, getattr(mod, "MARGIN", 0.025))
        st.setup_render(mod.SIZE, a.samples, a.scale)
        folder = a.out / f"{a.scene}-{theme}"
        folder.mkdir(parents=True, exist_ok=True)
        for f in todo:
            t0 = time.time()
            pose(f / n)
            st.shoot(folder / f"{f:04d}.png")
            print(f"{a.scene}-{theme} {f + 1}/{n} {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
