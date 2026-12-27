"""Export a machine as an STL, the 3D format that GitHub opens in a viewer you can turn, zoom and see inside.

    python scripts/blender/model.py                    # every machine of the profile, into models/
    python scripts/blender/model.py kiln --t 0.4       # one of them, at another moment of its loop

The same `build(studio)` and `pose(t)` that make the pictures: what is exported is the scene as it stands at `t`,
without the floor. An STL has no colours and no materials, only triangles, so the fine bevels that catch the light
in a render are simplified until the file is light enough to open on a phone.
"""
from __future__ import annotations

import argparse
import importlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import bpy  # noqa: E402  (first: it brings bmesh and mathutils with it)
import bmesh  # noqa: E402
import numpy as np  # noqa: E402

from studio import Studio  # noqa: E402

MACHINES = ["racks", "sorter", "slices", "forge", "kiln", "network", "record", "line"]
FLOOR = 60.0            # anything wider than this is the paper of the photo studio
SIZE_MM = 160.0         # longest side of the model: a desk ornament, if anyone prints it


def triangles(limit: int) -> np.ndarray:
    """Every visible triangle of the scene in world coordinates, simplified to about `limit` of them."""
    dg = bpy.context.evaluated_depsgraph_get()
    parts = []
    for inst in dg.object_instances:
        o = inst.object
        if o.type not in ("MESH", "FONT", "CURVE", "SURFACE") or not inst.show_self:
            continue
        me = o.to_mesh()
        if me is None or not me.polygons:
            continue
        bm = bmesh.new()
        bm.from_mesh(me)
        o.to_mesh_clear()
        bm.transform(inst.matrix_world)
        if max(max(v.co[k] for v in bm.verts) - min(v.co[k] for v in bm.verts) for k in range(3)) < FLOOR:
            parts.append(bm)
        else:
            bm.free()
    total = sum(sum(len(f.verts) - 2 for f in bm.faces) for bm in parts)
    out = []
    for bm in parts:
        if total > limit:
            simplify(bm, limit / total)
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
        out.append(np.array([[v.co[:] for v in f.verts] for f in bm.faces], dtype=np.float32).reshape(-1, 3, 3))
        bm.free()
    return np.concatenate(out)


def simplify(bm, ratio: float) -> None:
    """Fewer triangles, the same outline: small parts are left alone, and what is flat goes first."""
    if len(bm.faces) < 60:
        return
    me = bpy.data.meshes.new("simplify")
    bm.to_mesh(me)
    ob = bpy.data.objects.new("simplify", me)
    bpy.context.scene.collection.objects.link(ob)
    flat = ob.modifiers.new("flat", "DECIMATE")
    flat.decimate_type, flat.angle_limit = "DISSOLVE", 0.09
    fewer = ob.modifiers.new("fewer", "DECIMATE")
    fewer.ratio = min(1.0, ratio * 1.6)
    dg = bpy.context.evaluated_depsgraph_get()
    bm.clear()
    bm.from_mesh(ob.evaluated_get(dg).to_mesh())
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(me)


def write_stl(tris: np.ndarray, path: Path, title: str) -> None:
    lo, hi = tris.reshape(-1, 3).min(0), tris.reshape(-1, 3).max(0)
    tris = (tris - [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]) * (SIZE_MM / (hi - lo).max())
    a, b, c = tris[:, 0], tris[:, 1], tris[:, 2]
    n = np.cross(b - a, c - a)
    size = np.linalg.norm(n, axis=1)
    keep = size > 1e-9                                  # slivers without area confuse some viewers
    n, tris = n[keep] / size[keep, None], tris[keep]
    rec = np.zeros(len(tris), dtype=[("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")])
    rec["n"], rec["v"] = n, tris.reshape(-1, 9)
    with open(path, "wb") as f:
        f.write(title.encode()[:80].ljust(80))
        f.write(struct.pack("<I", len(rec)))
        f.write(rec.tobytes())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("scene", nargs="*", default=MACHINES)
    ap.add_argument("--t", type=float, default=None, help="moment of the loop, from 0 to 1 (default: the one of the still picture)")
    ap.add_argument("--limit", type=int, default=30000, help="triangles, more or less")
    ap.add_argument("--dest", type=Path, default=HERE.parent.parent / "models")
    a = ap.parse_args()
    a.dest.mkdir(parents=True, exist_ok=True)
    for name in a.scene or MACHINES:
        mod = importlib.import_module(f"scenes.{name}")
        pose = mod.build(Studio("light"))
        pose(getattr(mod, "STILL", 0.25) if a.t is None else a.t)
        path = a.dest / f"{name}.stl"
        tris = triangles(a.limit)
        write_stl(tris, path, f"{name}: a machine of github.com/carloslopezparga")
        print(f"{path.name}: {len(tris)} triangles, {path.stat().st_size / 1000:.0f} kB", flush=True)


if __name__ == "__main__":
    main()
