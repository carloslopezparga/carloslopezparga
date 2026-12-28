"""Export a machine for the browser: a GLB with its geometry, a JSON with everything that moves and a small picture of
the soft shadow it leaves on its base.

    python scripts/blender/web.py racks sorter --dest out/web

The same `build(studio)` and `pose(t)` that make the pictures. Here nothing is rendered: the scene is posed at every
frame of its loop and what changes is written down (where each part is, whether it is on show, how much each light
glows). Whatever never moves is merged into one mesh per material, so a phone has little to draw, and it carries its
own ambient occlusion, worked out here once: corners and contacts are dark without any effect on the page.

The viewer that plays it is in https://github.com/carloslopezparga/motionforge, in `src/taller/`; there,
`npm run taller -- ../carloslopezparga/out/web` compresses the geometry and puts everything in its place.
"""
from __future__ import annotations

import argparse
import importlib
import json
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import bpy  # noqa: E402  (first: it brings bmesh and mathutils with it)
import numpy as np  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402
from PIL import Image, ImageFilter  # noqa: E402

from studio import MATERIALS, ORANGE, THEMED, Studio  # noqa: E402

FPS = 18                # the speed the loops of the profile play at, unless the scene says otherwise
EPS = 1e-5
RAYS = 220              # directions over the whole sphere; half of them are tried from each point
REACH = 1.9             # how far something still takes light away
LONG = 0.45             # still faces are cut into pieces of about this size, so the shade has where to change
GROUND = 0.02           # one point of the shadow picture every so many units


class WebStudio(Studio):
    """The same parts with fewer segments: this one is drawn sixty times a second."""

    def box(self, size, *a, seg=4, r=0.05, **kw):
        return super().box(size, *a, seg=min(seg, 1 if r < 0.025 else 2 if r < 0.09 else 3), r=r, **kw)

    def cyl(self, radius, depth, *a, n=64, **kw):
        return super().cyl(radius, depth, *a, n=min(n, 72 if radius > 0.4 else 32 if radius > 0.12 else 16), **kw)

    def ball(self, radius, *a, sub=4, **kw):
        return super().ball(radius, *a, sub=min(sub, 3 if radius >= 0.19 else 2), **kw)

    def torus(self, radius, tube, *a, n=96, m=20, **kw):
        return super().torus(radius, tube, *a, n=min(n, 96 if radius > 0.5 else 32), m=min(m, 10), **kw)

    def rig(self, *a, **kw):
        """No lights: the browser has its own."""

    def camera(self, target=(0, 0, 0.6), azimuth=0.0, elevation=24.0, **kw):
        self.view = {"target": [round(v, 3) for v in target], "azimuth": azimuth, "elevation": elevation}


def geometry(o, dg):
    """Corners of the triangles of an object in its own space: positions, normals, and the material's name."""
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    me.calc_loop_triangles()
    n = len(me.loop_triangles)
    loops = np.empty(n * 3, dtype=np.int32)
    me.loop_triangles.foreach_get("loops", loops)
    verts = np.empty(len(me.loops), dtype=np.int32)
    me.loops.foreach_get("vertex_index", verts)
    co = np.empty(len(me.vertices) * 3, dtype=np.float32)
    me.vertices.foreach_get("co", co)
    no = np.empty(len(me.loops) * 3, dtype=np.float32)
    me.corner_normals.foreach_get("vector", no)
    pos, nor = co.reshape(-1, 3)[verts[loops]], no.reshape(-1, 3)[loops]
    ev.to_mesh_clear()
    return pos, nor


def moved(pos, nor, m: Matrix):
    a = np.array(m, dtype=np.float64)
    r = np.linalg.inv(a[:3, :3]).T
    n = nor @ r.T
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    pos = pos @ a[:3, :3].T + a[:3, 3]
    if np.linalg.det(a[:3, :3]) < 0:
        pos, n = (v.reshape(-1, 3, 3)[:, ::-1].reshape(-1, 3) for v in (pos, n))
    return pos.astype(np.float32), n.astype(np.float32)


def weld(pos, nor):
    """Corners that share position and normal become one vertex."""
    key = np.concatenate([np.round(pos * 2e4), np.round(nor * 200)], axis=1).astype(np.int32)
    _, first, index = np.unique(key, axis=0, return_index=True, return_inverse=True)
    return pos[first], nor[first], index.reshape(-1).astype(np.uint32)


def split(pos, nor):
    """Cut the long triangles in two by their longest side until none is longer than LONG."""
    tri, n = pos.reshape(-1, 3, 3), nor.reshape(-1, 3, 3)
    for _ in range(12):
        side = np.linalg.norm(tri - np.roll(tri, -1, axis=1), axis=2)        # side k goes from corner k to k+1
        k = side.argmax(1)
        big = side.max(1) > LONG
        if not big.any():
            break
        i, a = np.arange(len(tri))[big], k[big]
        b, c = (a + 1) % 3, (a + 2) % 3
        mid, mn = (tri[i, a] + tri[i, b]) / 2, n[i, a] + n[i, b]
        mn /= np.maximum(np.linalg.norm(mn, axis=1, keepdims=True), 1e-9)
        first = np.stack([tri[i, a], mid, tri[i, c]], 1), np.stack([n[i, a], mn, n[i, c]], 1)
        other = np.stack([mid, tri[i, b], tri[i, c]], 1), np.stack([mn, n[i, b], n[i, c]], 1)
        tri = np.concatenate([tri[~big], first[0], other[0]])
        n = np.concatenate([n[~big], first[1], other[1]])
    return tri.reshape(-1, 3).astype(np.float32), n.reshape(-1, 3).astype(np.float32)


def sphere(count: int):
    """Directions spread evenly (Fibonacci)."""
    k = np.arange(count) + 0.5
    z, a = 1 - 2 * k / count, np.pi * (1 + 5 ** 0.5) * k
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(a), r * np.sin(a), z], 1)


class Shade:
    """How much of the sky each point sees, with everything that stands still in the way."""

    def __init__(self, tris: np.ndarray):
        pts = tris.reshape(-1, 3)
        self.tree = BVHTree.FromPolygons(pts.tolist(), np.arange(len(pts)).reshape(-1, 3).tolist())
        self.dirs = sphere(RAYS)
        self.vecs = [Vector(d) for d in self.dirs]

    def at(self, pos, nor) -> np.ndarray:
        """NaN for a point that is inside another part: nobody will see it, and its darkness must not leak out."""
        cos = nor @ self.dirs.T
        out = np.ones(len(pos))
        cast = self.tree.ray_cast
        for i, (p, n) in enumerate(zip(pos, nor)):
            o = Vector(p + n * 0.012)
            lost = total = inside = 0.0
            for j in np.nonzero(cos[i] > 0.05)[0]:
                w = cos[i, j]
                total += w
                _, face, _, d = cast(o, self.vecs[j], REACH)
                if d is not None:
                    lost += w * (1 - d / REACH) ** 0.8
                    inside += w * (face.dot(self.vecs[j]) > 0)
            out[i] = np.nan if inside > 0.35 * total else 1 - lost / total
        return out

    def over(self, pos, nor, index) -> np.ndarray:
        """The shade of a mesh. Hidden corners take the value of the ones they touch."""
        ao = self.at(pos, nor)
        a, b = np.concatenate([index[:, [0, 1]], index[:, [1, 2]], index[:, [2, 0]]]).T
        a, b = np.concatenate([a, b]), np.concatenate([b, a])
        for _ in range(6):
            hole = np.isnan(ao)
            if not hole.any():
                break
            ok = hole[a] & ~hole[b]
            total, count = np.zeros(len(ao)), np.zeros(len(ao))
            np.add.at(total, a[ok], ao[b[ok]])
            np.add.at(count, a[ok], 1)
            fill = count > 0
            ao[fill] = total[fill] / count[fill]
        return np.nan_to_num(ao, nan=0.7)


class Glb:
    def __init__(self, bright):
        self.bright = bright
        self.bin, self.views, self.accessors, self.meshes, self.nodes, self.materials = bytearray(), [], [], [], [], []

    def accessor(self, arr, kind, target):
        while len(self.bin) % 4:
            self.bin.append(0)
        raw = arr.tobytes()
        self.views.append({"buffer": 0, "byteOffset": len(self.bin), "byteLength": len(raw), "target": target})
        self.bin += raw
        a = {"bufferView": len(self.views) - 1, "componentType": 5126 if arr.dtype == np.float32 else 5125,
             "count": len(arr), "type": kind}
        if kind == "VEC3":
            a["min"], a["max"] = arr.min(0).tolist(), arr.max(0).tolist()
        self.accessors.append(a)
        return len(self.accessors) - 1

    def material(self, name):
        for i, m in enumerate(self.materials):
            if m["name"] == name:
                return i
        self.materials.append({"name": name})
        return len(self.materials) - 1

    def mesh(self, parts, shade=None):
        """`parts`: material name -> list of (positions, normals). With `shade`, each vertex keeps its occlusion,
        except in what glows or lets light through."""
        prims = []
        for name, chunks in parts.items():
            pos, nor = np.concatenate([c[0] for c in chunks]), np.concatenate([c[1] for c in chunks])
            dull = shade and name not in self.bright
            if dull:
                pos, nor = split(pos, nor)
            p, n, i = weld(pos, nor)
            attributes = {"POSITION": self.accessor(p, "VEC3", 34962), "NORMAL": self.accessor(n, "VEC3", 34962)}
            if dull:
                ao = np.repeat(shade.over(p, n, i.reshape(-1, 3))[:, None], 3, 1).astype(np.float32)
                attributes["COLOR_0"] = self.accessor(ao, "VEC3", 34962)
            prims.append({"attributes": attributes, "indices": self.accessor(i, "SCALAR", 34963), "material": self.material(name)})
        self.meshes.append({"primitives": prims})
        return len(self.meshes) - 1

    def save(self, path: Path):
        doc = {"asset": {"version": "2.0", "generator": "scripts/blender/web.py"}, "scene": 0, "scenes": [{"nodes": [0]}],
               "nodes": self.nodes, "meshes": self.meshes, "materials": self.materials, "accessors": self.accessors,
               "bufferViews": self.views, "buffers": [{"byteLength": len(self.bin)}]}
        js = json.dumps(doc, separators=(",", ":")).encode()
        js += b" " * (-len(js) % 4)
        while len(self.bin) % 4:
            self.bin.append(0)
        with open(path, "wb") as f:
            f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(self.bin)))
            f.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
            f.write(struct.pack("<II", len(self.bin), 0x004E4942) + bytes(self.bin))


def hexed(rgba) -> str:
    enc = lambda c: 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055        # noqa: E731
    return "#" + "".join(f"{round(255 * max(0, min(1, enc(c)))):02x}" for c in rgba[:3])


def look(m) -> dict:
    """A Blender material, in the words of three.js."""
    i = m.node_tree.nodes["Principled BSDF"].inputs
    out = {"color": hexed(i["Base Color"].default_value), "roughness": round(i["Roughness"].default_value, 3)}
    if i["Metallic"].default_value:
        out["metalness"] = round(i["Metallic"].default_value, 3)
    if i["Coat Weight"].default_value:
        out["clearcoat"] = round(i["Coat Weight"].default_value, 3)
    if i["Alpha"].default_value < 1:
        out["opacity"] = round(i["Alpha"].default_value, 3)
    if i["Emission Strength"].default_value:
        out["emissive"] = hexed(i["Emission Color"].default_value)
    return out


def glow(m) -> float:
    return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value


def pack(values, scale):
    """Numbers as whole numbers, and just one if they are all the same."""
    a = np.round(np.array(values, dtype=np.float64) * scale).astype(int)
    return a[0].tolist() if (a == a[0]).all() else a.reshape(-1).tolist()


def export(name: str, dest: Path, theme: str) -> None:
    mod = importlib.import_module(f"scenes.{name}")
    st = WebStudio(theme)
    pose = mod.build(st)
    n = mod.FRAMES
    objs = [o for o in st.scene.objects if o.type in {"MESH", "CURVE", "FONT", "EMPTY"}]
    mats = {o.material_slots[0].material for o in objs if o.type != "EMPTY"}
    order = sorted(mats, key=lambda m: m.name)
    label = {}
    for m in order:                                             # equal looks that glow together are one material
        label[m] = m.name
    world, shown, lights = [], [], []
    for f in range(n):
        pose(f / n)
        bpy.context.view_layer.update()
        world.append([o.matrix_world.copy() for o in objs])
        shown.append([not o.hide_render for o in objs])
        lights.append([glow(m) for m in order])

    # some parts wait out of sight for the whole loop: they stay at home
    out = {k for k, o in enumerate(objs) if o.type != "EMPTY" and not any(s[k] for s in shown)}
    objs = [o for k, o in enumerate(objs) if k not in out]
    world = [[m for k, m in enumerate(w) if k not in out] for w in world]
    shown = [[v for k, v in enumerate(w) if k not in out] for w in shown]

    # who moves by itself: its place relative to its parent, or whether it can be seen, changes along the loop
    at = {o: k for k, o in enumerate(objs)}
    near = lambda a, b: all(abs(x - y) < EPS for r, s in zip(a, b) for x, y in zip(r, s))      # noqa: E731
    moves = set()
    for o, k in at.items():
        p = at.get(o.parent)
        rel = [(world[f][p].inverted_safe() @ world[f][k]) if p is not None else world[f][k] for f in range(n)]
        if any(not near(rel[0], r) for r in rel) or len({s[k] for s in shown}) > 1:
            moves.add(o)
    # a whole object that comes and goes with everything that hangs from it: only its root needs to know
    for o in sorted(moves, key=lambda o: len(chain(o))):
        k = at[o]
        for c in descendants(o, objs):
            j = at[c]
            if c in moves and all(shown[f][j] == shown[f][k] for f in range(n)):
                p = at[c.parent]
                rel = [world[f][p].inverted_safe() @ world[f][j] for f in range(n)]
                if all(near(rel[0], r) for r in rel):
                    moves.discard(c)

    owner = {o: next((a for a in [o, *chain(o)] if a in moves), None) for o in objs}
    # glows with the same track and the same look can share a material
    lights = np.array(lights)
    seen: dict = {}
    for j, m in enumerate(order):
        key = (json.dumps(look(m), sort_keys=True), tuple(np.round(lights[:, j], 3)))
        label[m] = seen.setdefault(key, m.name if (lights[:, j] == lights[0, j]).all() else f"light{len(seen)}")

    dg = bpy.context.evaluated_depsgraph_get()
    glb = Glb({label[m] for j, m in enumerate(order) if lights[:, j].max() > 0 or "opacity" in look(m)})
    glb.nodes.append({"name": "machine", "rotation": [-0.70710678, 0, 0, 0.70710678], "children": []})     # Z up -> Y up
    cache: dict = {}
    shared: dict = {}
    f0 = next((f for f in range(n) if all(shown[f])), 0)

    def shape(o):
        if o.data.name not in cache:
            cache[o.data.name] = geometry(o, dg)
        return cache[o.data.name]

    def mesh_of(group, root, shade=None):
        parts: dict = {}
        for o in group:
            rel = (world[f0][at[root]].inverted_safe() if root else Matrix()) @ world[f0][at[o]]
            pos, nor = shape(o)
            if o is not root:
                pos, nor = moved(pos, nor, rel)
            parts.setdefault(label[o.material_slots[0].material], []).append((pos, nor))
        return glb.mesh(parts, shade)

    groups: dict = {}
    for o in objs:
        if o.type != "EMPTY":
            groups.setdefault(owner[o], []).append(o)
    index, tracks = {None: 0}, {}
    still = [moved(*shape(o), world[f0][at[o]])[0] for o in groups.get(None, [])]
    shade = Shade(np.concatenate(still))
    for root in [None, *sorted(moves, key=lambda o: (len(chain(o)), at[o]))]:
        group = groups.get(root, [])
        node = {"name": "still" if root is None else f"part{len(index)}"}
        if group:
            key = (group[0].data.name, group[0].material_slots[0].material.name) if group == [root] else None
            if key and key in shared:
                node["mesh"] = shared[key]
            else:
                node["mesh"] = mesh_of(group, root, None if root else shade)
                if key:
                    shared[key] = node["mesh"]
        elif root is None:
            continue
        glb.nodes.append(node)
        me = len(glb.nodes) - 1
        if root is None:
            glb.nodes[0]["children"].append(me)
            continue
        index[root] = me
        up = next((a for a in chain(root) if a in moves), None)
        glb.nodes[index[up]].setdefault("children", []).append(me)
        k, u = at[root], at.get(up)
        rel = [(world[f][u].inverted_safe() @ world[f][k]) if up else world[f][k] for f in range(n)]
        p, q, s = zip(*(r.decompose() for r in rel))
        q = [list(v) for v in q]
        for a, b in zip(q, q[1:]):                              # the short way round between two frames
            if sum(x * y for x, y in zip(a, b)) < 0:
                b[:] = [-x for x in b]
        track = {"p": pack([v[:] for v in p], 1000), "q": pack([(v[1], v[2], v[3], v[0]) for v in q], 10000),
                 "s": pack([v[:] for v in s], 1000)}
        on = [int(shown[f][k]) for f in range(n)]
        if not all(on):
            track["v"] = "".join(map(str, on))
        tracks[node["name"]] = {c: v for c, v in track.items() if v not in ([0, 0, 0], [0, 0, 0, 10000], [1000, 1000, 1000])
                                or c == "v"}

    materials = {}
    for j, m in enumerate(order):
        d = look(m)
        lit = lights[:, j]
        if lit.max() > 0:
            d["emissive"] = hexed(m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value)
            d["glow"] = round(float(lit[0]), 3) if (lit == lit[0]).all() else [round(float(v), 3) for v in lit]
        materials[label[m]] = d
    used = {m["name"] for m in glb.materials}
    dest.mkdir(parents=True, exist_ok=True)
    glb.save(dest / f"{name}.glb")

    # the base every machine stands on: its top is at z = 0
    base = next(o for o in objs if o.type == "MESH" and o.material_slots[0].material.name == "slab")
    pts = moved(*shape(base), world[f0][at[base]])[0]
    (x0, y0, _), (x1, y1, _) = pts.min(0) + 0.1, pts.max(0) - 0.1
    w, h = round((x1 - x0) / GROUND / 4), round((y1 - y0) / GROUND / 4)
    gx, gy = np.meshgrid(x0 + (np.arange(w) + 0.5) * (x1 - x0) / w, y1 - (np.arange(h) + 0.5) * (y1 - y0) / h)
    grid = np.stack([gx.ravel(), gy.ravel(), np.zeros(w * h)], 1)
    dark = 1 - np.nan_to_num(shade.at(grid, np.tile([0.0, 0.0, 1.0], (w * h, 1))), nan=0.15).reshape(h, w)
    im = Image.fromarray((np.clip(dark, 0, 1) * 255).astype(np.uint8)).resize((w * 4, h * 4), Image.BICUBIC)
    im.filter(ImageFilter.GaussianBlur(2)).save(dest / f"{name}-base.webp", quality=80, method=6)

    doc = {"frames": n, "seconds": round(n / getattr(mod, "FPS", FPS), 3), "view": st.view,
           "base": [round(float(v), 3) for v in (x0, y0, x1, y1)],
           "materials": {k: v for k, v in sorted(materials.items()) if k in used}, "parts": tracks}
    (dest / f"{name}.json").write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
    tris = sum(glb.accessors[p["indices"]]["count"] // 3 * sum(1 for x in glb.nodes if x.get("mesh") == i)
               for i, me in enumerate(glb.meshes) for p in me["primitives"])
    print(f"{name}: {tris} triangles, {len(tracks)} moving parts, {len(used)} materials, "
          f"glb {(dest / f'{name}.glb').stat().st_size // 1000} kB, json {(dest / f'{name}.json').stat().st_size // 1000} kB",
          flush=True)


def chain(o) -> list:
    out = []
    while o.parent:
        o = o.parent
        out.append(o)
    return out


def descendants(o, objs) -> list:
    return [c for c in objs if o in chain(c)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("scene", nargs="+")
    ap.add_argument("--theme", choices=["dark", "light"], default="dark")
    ap.add_argument("--dest", type=Path, default=HERE.parent.parent / "out" / "web")
    a = ap.parse_args()
    for name in a.scene:
        export(name, a.dest, a.theme)


if __name__ == "__main__":
    main()
