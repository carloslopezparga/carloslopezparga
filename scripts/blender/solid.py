"""Export a machine as one solid, at the moment of its still picture.

    python scripts/blender/solid.py racks sorter --dest assets/solids

GitHub opens any .stl in a viewer of its own, where it can be turned: the machine in 3D without leaving the repository
and with nothing to install. The same `build(studio)` and `pose(t)` that make the pictures. A solid has one colour and
does not move; for the machine at work, `web.py`.
"""
from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import bpy  # noqa: E402  (first: it brings bmesh and mathutils with it)
import numpy as np  # noqa: E402

from web import WebStudio, geometry, moved  # noqa: E402

SCALE = 20              # millimetres per unit of the scene: a machine that would fit in two hands
FACE = np.dtype([("normal", "<f4", 3), ("corners", "<f4", (3, 3)), ("spare", "<u2")])


class SolidStudio(WebStudio):
    """The same parts with even fewer segments: with a single colour, a rounder edge does not show."""

    def box(self, size, *a, seg=1, r=0.05, **kw):
        return super().box(size, *a, seg=1, r=0 if r < 0.025 else r, **kw)

    def cyl(self, radius, depth, *a, n=64, **kw):
        return super().cyl(radius, depth, *a, n=min(n, 48 if radius > 0.4 else 24 if radius > 0.12 else 12), **kw)

    def ball(self, radius, *a, sub=2, **kw):
        return super().ball(radius, *a, sub=2 if radius >= 0.12 else 1, **kw)

    def torus(self, radius, tube, *a, n=96, m=20, **kw):
        return super().torus(radius, tube, *a, n=min(n, 48 if radius > 0.5 else 24), m=min(m, 8), **kw)


def solid(name: str) -> np.ndarray:
    """Every face that can be seen in the still picture."""
    mod = importlib.import_module(f"scenes.{name}")
    mod.build(SolidStudio("light"))(getattr(mod, "STILL", 0.25))
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    pieces = []
    for o in bpy.context.scene.objects:
        if o.type not in {"MESH", "CURVE", "FONT"} or o.hide_render or abs(o.matrix_world.determinant()) < 1e-9:
            continue
        pos, _ = geometry(o, dg)
        pieces.append(moved(pos, pos + 1, o.matrix_world)[0])
    corners = np.concatenate(pieces).reshape(-1, 3, 3) * SCALE
    normal = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    area = np.linalg.norm(normal, axis=1)
    keep = area > 1e-6
    out = np.zeros(int(keep.sum()), FACE)
    out["corners"], out["normal"] = corners[keep], normal[keep] / area[keep, None]
    return out


def save(faces: np.ndarray, path: Path, title: str) -> None:
    """Binary STL: 80 bytes to say what it is, how many faces, and 50 bytes for each one."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(title.encode("ascii")[:80].ljust(80) + np.uint32(len(faces)).tobytes() + faces.tobytes())
    size = np.ptp(faces["corners"].reshape(-1, 3), axis=0)
    print(f"{path}: {len(faces)} faces, {path.stat().st_size / 1024:.0f} KB, {size[0]:.0f} x {size[1]:.0f} x {size[2]:.0f} mm")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scenes", nargs="+")
    ap.add_argument("--dest", type=Path, default=Path("assets/solids"))
    a = ap.parse_args()
    for scene in a.scenes:
        save(solid(scene), a.dest / f"{scene}.stl", f"{scene}, by Carlos Lopez Parga: scripts/blender/scenes/{scene}.py")
