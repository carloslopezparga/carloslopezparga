"""One machine in its three states at once: the mesh, plaster under the studio lights, and finished.

    python scripts/blender/render.py line                      # the finished one, into out/
    python scripts/blender/stages.py line                      # the other two, and the three together
    python scripts/blender/pack.py line --frames out/stages --name stages --width 960 --quality 70

Two blades of light part the picture, and they sway while the machine works. Mesh and plaster are only
rendered where they are going to be seen, so the three cost little more than one.
"""
from __future__ import annotations

import argparse
import importlib
import math
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

AT, SWAY, LEAN = (0.387, 0.615), 0.12, 0.10       # where the blades rest, how far they go, how much they lean
BLADE = {"dark": (230, 237, 243, 150), "light": (31, 35, 40, 120)}


def blades(t: float) -> tuple[float, float]:
    """Where the two of them are at moment `t` of the loop, at half height. The second follows the first."""
    return AT[0] + SWAY * math.sin(math.tau * t), AT[1] + SWAY * math.sin(math.tau * (t - 0.09))


def together(mesh, plaster, finished, t: float, theme: str) -> Image.Image:
    """The three pictures, each one on its side of the blades."""
    a, b, c = (np.asarray(im.convert("RGBA")).astype(np.float32) for im in (mesh, plaster, finished))
    h, w = c.shape[:2]
    u = (np.arange(w)[None, :] + 0.5) / w + LEAN * ((np.arange(h)[:, None] + 0.5) / h - 0.5)
    first, second = blades(t)
    left, right = ((u - first) * w + 0.5).clip(0, 1)[..., None], ((u - second) * w + 0.5).clip(0, 1)[..., None]

    def mix(x, y, k):                                       # by alpha, so no dark edge shows at the seam
        alpha = x[..., 3:] * (1 - k) + y[..., 3:] * k
        colour = x[..., :3] * x[..., 3:] * (1 - k) + y[..., :3] * y[..., 3:] * k
        return np.concatenate([np.divide(colour, alpha, out=np.zeros_like(colour), where=alpha > 0), alpha], -1)

    out = Image.fromarray(np.rint(mix(mix(a, b, left), c, right)).clip(0, 255).astype(np.uint8))
    *ink, strength = BLADE[theme]
    fade = np.sin(np.pi * ((np.arange(h) + 0.5) / h)).clip(0, 1)[:, None] ** 0.6      # it dies at both ends
    for x in (first, second):
        line = (1.4 - np.abs((u - x) * w)).clip(0, 1) * fade * strength
        layer = np.zeros((h, w, 4), np.uint8)
        layer[..., :3], layer[..., 3] = ink, np.rint(line)
        out.alpha_composite(Image.fromarray(layer))
    return out


def main() -> None:
    from studio import Studio

    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--theme", choices=["dark", "light", "both"], default="both")
    ap.add_argument("--frames", help="only these frames, e.g. 0,12,24")
    ap.add_argument("--width", type=int, default=960)
    ap.add_argument("--samples", type=int, default=24)
    ap.add_argument("--out", type=Path, default=HERE.parent.parent / "out", help="where render.py left the finished frames")
    a = ap.parse_args()
    mod = importlib.import_module(f"scenes.{a.scene}")
    todo = [int(x) for x in a.frames.split(",")] if a.frames else range(mod.FRAMES)

    for theme in ["dark", "light"] if a.theme == "both" else [a.theme]:
        st = Studio(theme)
        pose = mod.build(st)
        st.fit(pose, mod.SIZE, getattr(mod, "MARGIN", 0.025))
        folder = a.out / "stages" / f"{a.scene}-{theme}"
        folder.mkdir(parents=True, exist_ok=True)
        for f in todo:
            t0, t = time.time(), f / mod.FRAMES
            first, second = blades(t)
            pose(t)
            pictures = []
            for look, x0, x1 in (("mesh", 0.0, first), ("plaster", first, second)):
                st.setup_render(mod.SIZE, a.samples, a.width / mod.SIZE[0])
                st.look(look)
                st.only(x0 - LEAN / 2 - 0.01, x1 + LEAN / 2 + 0.01)
                st.shoot(folder / f"{look}.png")
                pictures.append(Image.open(folder / f"{look}.png").convert("RGBA"))
                (folder / f"{look}.png").unlink()
            finished = Image.open(a.out / f"{a.scene}-{theme}" / f"{f:04d}.png").convert("RGBA")
            finished = finished.resize(pictures[0].size, Image.LANCZOS)
            together(*pictures, finished, t, theme).save(folder / f"{f:04d}.png")
            print(f"{a.scene}-{theme} {f + 1}/{mod.FRAMES} {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
