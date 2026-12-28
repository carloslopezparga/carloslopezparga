"""The photo studio every scene of the profile is shot in.

One lens, one light rig, one palette. A scene only builds its machine and says
how it moves: `build(studio) -> pose(t)`, with `t` running from 0 to 1 over the
loop. `pose(1)` must equal `pose(0)`, so the animated image plays forever.

Orange is what goes in, cyan is what comes out: the same two accents as the
rest of the brand (`.design/DESIGN.md`), used with one meaning everywhere.
"""
from __future__ import annotations

import math
import tempfile
from pathlib import Path

import bpy  # first: it brings bmesh and mathutils with it
import bmesh
from mathutils import Vector

FONTS = Path(__file__).resolve().parent.parent / "fonts"
TAU = math.tau


def srgb(hex_color: str) -> tuple[float, float, float, float]:
    """#RRGGBB as the linear colour Blender works in."""
    out = []
    for i in (1, 3, 5):
        c = int(hex_color[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1.0)


ORANGE, CYAN = "#FF6A2B", "#3FD0E0"

# name: colour, roughness, metallic, coat, extra
MATERIALS = {
    "bone": dict(color="#E9E6DF", rough=0.42, coat=0.15),
    "chalk": dict(color="#F6F5F2", rough=0.55),
    "stone": dict(color="#9AA5B1", rough=0.5),
    "slate": dict(color="#4A5766", rough=0.45, coat=0.1),
    "graphite": dict(color="#222C38", rough=0.42, coat=0.2),
    "rubber": dict(color="#2B3541", rough=0.85),
    "steel": dict(color="#C9D1DA", rough=0.24, metal=1.0),
    "brass": dict(color="#E0A15A", rough=0.26, metal=1.0),
    "orange": dict(color=ORANGE, rough=0.36, coat=0.35),
    "cyan": dict(color=CYAN, rough=0.32, coat=0.35),
    "cyan_deep": dict(color="#1597A8", rough=0.36, coat=0.3),
    "olive": dict(color="#7C6A2C", rough=0.6),
    "pit": dict(color="#8A5A34", rough=0.62),
    "carbon": dict(color="#14181D", rough=0.35, metal=0.3),
}


# Colours that depend on the page the picture sits on.
THEMED = {
    "slab": {"dark": dict(color="#18222E", rough=0.5, coat=0.12), "light": dict(color="#E8ECF1", rough=0.5)},
    "slab2": {"dark": dict(color="#223041", rough=0.45, coat=0.12), "light": dict(color="#D5DCE4", rough=0.5)},
    "letters": {"dark": dict(color="#F4F6F8", rough=0.4, coat=0.2), "light": dict(color="#1B2430", rough=0.4, coat=0.3)},
}


class Studio:
    def __init__(self, theme: str = "dark"):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.theme = theme
        self.scene = bpy.context.scene
        self.root = self.scene.collection
        self._mats: dict = {}
        self._meshes: dict = {}
        self._fonts: dict = {}
        self._keyspace = ""
        self.island = None      # set by `place`: everything built hangs from it, and light and camera are ignored

    def place(self, module, loc, scale: float, turn: float = 0.0):
        """Build another scene as a small island of this one. Returns its pose."""
        self.island = None
        self.island = self.empty(loc, (0, 0, math.radians(turn)))
        self.island.scale = (scale,) * 3
        self._keyspace = module.__name__
        pose = module.build(self)
        self.island, self._keyspace = None, ""
        return pose

    # ── materials ────────────────────────────────────────────────────────────
    def mat(self, name: str):
        if name in self._mats:
            return self._mats[name]
        spec = THEMED[name][self.theme] if name in THEMED else MATERIALS[name]
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = srgb(spec["color"])
        b.inputs["Roughness"].default_value = spec["rough"]
        b.inputs["Metallic"].default_value = spec.get("metal", 0.0)
        b.inputs["Coat Weight"].default_value = spec.get("coat", 0.0)
        b.inputs["Coat Roughness"].default_value = 0.18
        self._mats[name] = m
        return m

    def glow(self, color: str, strength: float = 3.0, key: str | None = None):
        """An emissive material; pass a `key` to get one of its own to animate."""
        k = ("glow", color, strength, key and f"{self._keyspace}{key}")
        if k not in self._mats:
            m = bpy.data.materials.new(f"glow-{key or color}")
            m["orange"] = color == ORANGE
            m.use_nodes = True
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Base Color"].default_value = srgb(color)
            b.inputs["Roughness"].default_value = 0.4
            # A bright orange turns to salmon on its way to white: a redder light keeps the hue.
            b.inputs["Emission Color"].default_value = srgb("#FF4308" if color == ORANGE else color)
            self._mats[k] = m
            self.set_glow(m, strength)
        return self._mats[k]

    def set_glow(self, m, strength: float) -> None:
        """Set how bright an emissive material is; the curve keeps peaks from burning to white, and on a
        white page, where everything is brighter already, lights stay lower still."""
        strength = strength / (1 + strength / 4) * (0.5 if self.theme == "light" else 1) * (0.42 if m.get("orange") else 1)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = strength

    def acrylic(self, color: str, alpha: float = 0.35, rough: float = 0.12, glow: float = 0.0, key: str = ""):
        """Tinted sheet: see-through without the cost (and the noise) of real refraction."""
        k = ("acrylic", color, alpha, rough, glow, f"{self._keyspace}{key}")
        if k not in self._mats:
            m = bpy.data.materials.new("acrylic")
            m.use_nodes = True
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Base Color"].default_value = srgb(color)
            b.inputs["Roughness"].default_value = rough
            b.inputs["Alpha"].default_value = alpha
            b.inputs["Coat Weight"].default_value = 0.6
            b.inputs["Coat Roughness"].default_value = 0.05
            b.inputs["Emission Color"].default_value = srgb("#FF4308" if color == ORANGE else color)
            b.inputs["Emission Strength"].default_value = glow
            self._mats[k] = m
        return self._mats[k]

    # ── objects ──────────────────────────────────────────────────────────────
    def _object(self, name, mesh, material, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), parent=None):
        o = bpy.data.objects.new(name, mesh)
        self.root.objects.link(o)
        o.location, o.rotation_euler, o.scale = loc, rot, scale
        parent = parent or self.island
        if parent:
            o.parent = parent
        if material is not None:
            m = self.mat(material) if isinstance(material, str) else material
            if not mesh.materials:
                mesh.materials.append(None)
            o.material_slots[0].link = "OBJECT"
            o.material_slots[0].material = m
        return o

    def empty(self, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
        o = bpy.data.objects.new("empty", None)
        self.root.objects.link(o)
        o.location, o.rotation_euler = loc, rot
        parent = parent or self.island
        if parent:
            o.parent = parent
        return o

    def _mesh(self, key, fill):
        """Meshes are cached by their dimensions: a hundred equal cubes are one mesh."""
        if key not in self._meshes:
            bm = bmesh.new()
            fill(bm)
            me = bpy.data.meshes.new(str(key[0]))
            bm.to_mesh(me)
            bm.free()
            self._meshes[key] = me
        return self._meshes[key]

    def box(self, size, material="bone", loc=(0, 0, 0), rot=(0, 0, 0), r=0.05, seg=4, parent=None, base=False):
        """Rounded box. With `base`, `loc` is the centre of its underside."""
        sx, sy, sz = size
        r = min(r, sx * 0.49, sy * 0.49, sz * 0.49)

        def fill(bm):
            bmesh.ops.create_cube(bm, size=1)
            bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
            if r > 0:
                bmesh.ops.bevel(bm, geom=list(bm.edges), offset=r, segments=seg, profile=0.5, affect="EDGES")
            for face in bm.faces:
                face.smooth = True

        me = self._mesh(("box", sx, sy, sz, r, seg), fill)
        self._flat_shade(me)
        if base:
            loc = (loc[0], loc[1], loc[2] + sz / 2)
        return self._object("box", me, material, loc, rot, parent=parent)

    @staticmethod
    def _flat_shade(me):
        # Weighted normals keep the big faces flat and the bevels round.
        if me.get("shaded"):
            return
        me["shaded"] = 1
        me.shade_smooth()
        if hasattr(me, "set_sharp_from_angle"):
            me.set_sharp_from_angle(angle=math.radians(35))

    def cyl(self, radius, depth, material="steel", loc=(0, 0, 0), rot=(0, 0, 0), r=0.03, n=64, r2=None,
            parent=None, base=False):
        r2 = radius if r2 is None else r2
        r = min(r, depth * 0.45, max(radius, r2) * 0.45)

        def fill(bm):
            bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=radius, radius2=r2, depth=depth)
            if r > 0:
                rim = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6]
                bmesh.ops.bevel(bm, geom=rim, offset=r, segments=3, profile=0.5, affect="EDGES")

        me = self._mesh(("cyl", radius, r2, depth, r, n), fill)
        self._flat_shade(me)
        if base:
            loc = (loc[0], loc[1], loc[2] + depth / 2)
        return self._object("cyl", me, material, loc, rot, parent=parent)

    def ball(self, radius, material="cyan", loc=(0, 0, 0), scale=(1, 1, 1), sub=4, parent=None):
        def fill(bm):
            bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=radius)

        me = self._mesh(("ball", radius, sub), fill)
        if not me.get("shaded"):
            me["shaded"] = 1
            me.shade_smooth()
        return self._object("ball", me, material, loc, scale=scale, parent=parent)

    def torus(self, radius, tube, material="steel", loc=(0, 0, 0), rot=(0, 0, 0), n=96, m=20, parent=None,
              arc=TAU, square=False):
        """Ring. `square` gives it a flat, bevelled section instead of a round one."""
        def fill(bm):
            section = []
            if square:
                w, h, c = tube if isinstance(tube, tuple) else (tube, tube, tube * 0.3)
                for a, b in [(-w, -h + c), (-w, h - c), (-w + c, h), (w - c, h), (w, h - c), (w, -h + c),
                             (w - c, -h), (-w + c, -h)]:
                    section.append((a, b))
            else:
                section = [(tube * math.cos(TAU * j / m), tube * math.sin(TAU * j / m)) for j in range(m)]
            closed = abs(arc - TAU) < 1e-6
            steps = n if closed else n + 1
            rings = []
            for i in range(steps):
                a = arc * i / n
                rings.append([bm.verts.new(((radius + u) * math.cos(a), (radius + u) * math.sin(a), v))
                              for u, v in section])
            k = len(section)
            for i in range(n):
                A, B = rings[i], rings[(i + 1) % steps]
                for j in range(k):
                    bm.faces.new((A[j], B[j], B[(j + 1) % k], A[(j + 1) % k]))
            if not closed:
                bm.faces.new(rings[0])
                bm.faces.new(list(reversed(rings[-1])))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

        me = self._mesh(("torus", radius, tube, n, m, arc, square), fill)
        self._flat_shade(me)
        return self._object("torus", me, material, loc, rot, parent=parent)

    def gear(self, radius, teeth, depth=0.18, material="steel", loc=(0, 0, 0), rot=(0, 0, 0), tooth=0.12,
             hole=0.3, parent=None):
        """A gear in the XY plane; it repeats itself every 1/teeth of a turn."""
        def fill(bm):
            prof = []
            for i in range(teeth):
                for f, rr in ((0.0, radius), (0.18, radius + tooth), (0.42, radius + tooth), (0.6, radius)):
                    a = TAU * (i + f) / teeth
                    prof.append((rr * math.cos(a), rr * math.sin(a)))
            n = len(prof)
            inner = [(radius * hole * math.cos(TAU * i / n), radius * hole * math.sin(TAU * i / n)) for i in range(n)]
            top, bot, itop, ibot = [], [], [], []
            for (x, y), (u, v) in zip(prof, inner):
                top.append(bm.verts.new((x, y, depth / 2)))
                bot.append(bm.verts.new((x, y, -depth / 2)))
                itop.append(bm.verts.new((u, v, depth / 2)))
                ibot.append(bm.verts.new((u, v, -depth / 2)))
            for i in range(n):
                j = (i + 1) % n
                bm.faces.new((top[i], top[j], itop[j], itop[i]))
                bm.faces.new((bot[j], bot[i], ibot[i], ibot[j]))
                bm.faces.new((bot[i], bot[j], top[j], top[i]))
                bm.faces.new((ibot[j], ibot[i], itop[i], itop[j]))
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            edges = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6 and e.is_manifold
                     and e.calc_face_angle(0) > 1.0]
            bmesh.ops.bevel(bm, geom=edges, offset=0.015, segments=2, profile=0.5, affect="EDGES")

        me = self._mesh(("gear", radius, teeth, depth, tooth, hole), fill)
        self._flat_shade(me)
        return self._object("gear", me, material, loc, rot, parent=parent)

    def extrude(self, points, depth, material="bone", loc=(0, 0, 0), rot=(0, 0, 0), r=0.0, holes=(), parent=None,
                name="extrude"):
        """A flat outline (XY) with thickness along Z, centred on it."""
        cu = bpy.data.curves.new(name, "CURVE")
        cu.dimensions, cu.fill_mode = "2D", "BOTH"
        cu.extrude = max(0.0, depth / 2 - r)
        cu.bevel_depth, cu.bevel_resolution = r, 3
        cu.offset = -r
        for ring in (points, *holes):
            sp = cu.splines.new("POLY")
            sp.points.add(len(ring) - 1)
            for p, (x, y) in zip(sp.points, ring):
                p.co = (x, y, 0, 1)
            sp.use_cyclic_u = True
        return self._curve_object(cu, material, loc, rot, parent)

    def tube(self, points, radius, material="steel", parent=None, loc=(0, 0, 0), smooth=True, cyclic=False):
        """A rod or cable through 3D points."""
        cu = bpy.data.curves.new("tube", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = radius, 5, True
        if smooth and len(points) > 2:
            sp = cu.splines.new("NURBS")
            sp.points.add(len(points) - 1)
            for p, co in zip(sp.points, points):
                p.co = (*co, 1)
            sp.order_u, sp.use_endpoint_u, sp.resolution_u = 3, not cyclic, 8
        else:
            sp = cu.splines.new("POLY")
            sp.points.add(len(points) - 1)
            for p, co in zip(sp.points, points):
                p.co = (*co, 1)
        sp.use_cyclic_u = cyclic
        return self._curve_object(cu, material, loc, (0, 0, 0), parent)

    def _curve_object(self, cu, material, loc, rot, parent):
        cu.materials.append(self.mat(material) if isinstance(material, str) else material)
        o = bpy.data.objects.new(cu.name, cu)
        self.root.objects.link(o)
        o.location, o.rotation_euler = loc, rot
        parent = parent or self.island
        if parent:
            o.parent = parent
        return o

    # ── type ─────────────────────────────────────────────────────────────────
    def font(self, filename: str):
        if filename not in self._fonts:
            from fontTools.ttLib import TTFont  # the repo keeps WOFF2; Blender reads TTF
            tt = TTFont(FONTS / filename)
            tt.flavor = None
            tmp = Path(tempfile.mkdtemp()) / (Path(filename).stem + ".ttf")
            tt.save(str(tmp))
            self._fonts[filename] = bpy.data.fonts.load(str(tmp))
        return self._fonts[filename]

    def text(self, body, size=1.0, depth=0.2, material="bone", loc=(0, 0, 0), rot=(math.pi / 2, 0, 0), r=0.015,
             align="CENTER", font="chakra-petch-latin-700-normal.woff2", tracking=1.0, parent=None):
        """Extruded lettering, standing up and facing the camera by default."""
        cu = bpy.data.curves.new("text", "FONT")
        cu.body, cu.font, cu.size = body, self.font(font), size
        cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.offset = depth / 2, r, 3, -r
        cu.align_x, cu.space_character = align, tracking
        return self._curve_object(cu, material, loc, rot, parent)

    # ── light and camera ─────────────────────────────────────────────────────
    def area(self, loc, target, size, power, color="#FFFFFF", size_y=None):
        d = bpy.data.lights.new("area", "AREA")
        d.energy, d.color, d.size = power, srgb(color)[:3], size
        if size_y:
            d.shape, d.size_y = "RECTANGLE", size_y
        o = bpy.data.objects.new("area", d)
        self.root.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        return o

    def rig(self, radius: float = 6.0, target=(0, 0, 0.6), floor: float | None = 0.0, power: float = 1.0):
        """Big warm key from the upper left, a cool edge from behind, a quiet fill. Scales with the set.
        `floor` is the height of the invisible ground that only catches the shadow."""
        if self.island:
            return
        k = radius ** 2 * power
        x, y, z = target
        light = self.theme == "light"
        self.area((x - radius * 0.9, y - radius * 0.9, z + radius * 1.35), target, radius * 0.95,
                  (17 if light else 21) * k, "#FFF1E2")
        self.area((x + radius * 1.0, y + radius * 1.1, z + radius * 0.8), target, radius * 0.8,
                  (9 if light else 15) * k, "#BFE4FF")
        self.area((x - radius * 1.2, y + radius * 0.9, z + radius * 0.5), target, radius * 0.6,
                  (3 if light else 5) * k, "#E9DDD6")
        w = bpy.data.worlds.new("world")
        self.scene.world = w
        w.use_nodes = True
        bg = w.node_tree.nodes["Background"]
        bg.inputs[0].default_value = srgb("#EEF3F8" if light else "#AFC4DA")
        bg.inputs[1].default_value = 0.75 if light else 0.42
        if floor is not None:
            me = self._mesh(("floor",), lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=60))
            o = self._object("floor", me, "chalk", (0, 0, floor))
            o.is_shadow_catcher = True
            self.floor = o

    def camera(self, target=(0, 0, 0.6), azimuth=0.0, elevation=24.0, distance=16.0, lens=70.0, fstop=None,
               shift=(0.0, 0.0), focus=None):
        """Orbit camera: degrees around Z (0 = from the front) and above the floor."""
        if self.island:
            return None
        az, el = math.radians(azimuth), math.radians(elevation)
        t = Vector(target)
        eye = t + distance * Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
        d = bpy.data.cameras.new("cam")
        d.lens, d.shift_x, d.shift_y = lens, *shift
        d.clip_end = 400
        if fstop:
            d.dof.use_dof, d.dof.aperture_fstop = True, fstop
            d.dof.focus_distance = (Vector(focus) - eye).length if focus else distance
        o = bpy.data.objects.new("cam", d)
        self.root.objects.link(o)
        o.location = eye
        o.rotation_euler = (t - eye).to_track_quat("-Z", "Y").to_euler()
        self.scene.camera = o
        return o

    def fit(self, pose, size, margin=0.025, at=(0.0, 0.25, 0.5, 0.75)):
        """Zoom and shift the camera so everything that is drawn during the loop fills the frame."""
        cam = self.scene.camera
        u0 = v0 = 9e9
        u1 = v1 = -9e9
        for t in at:
            pose(t)
            bpy.context.view_layer.update()
            inv = cam.matrix_world.inverted()
            for o in self.scene.objects:
                if o.type not in {"MESH", "CURVE", "FONT"} or o.hide_render or getattr(o, "is_shadow_catcher", False):
                    continue
                for corner in o.bound_box:
                    p = inv @ (o.matrix_world @ Vector(corner))
                    u, v = p.x / -p.z, p.y / -p.z
                    u0, u1, v0, v1 = min(u0, u), max(u1, u), min(v0, v), max(v1, v)
        ratio = size[1] / size[0]
        k = min((1 - 2 * margin) / (u1 - u0), (1 - 2 * margin / ratio) * ratio / (v1 - v0))
        cam.data.lens = k * cam.data.sensor_width
        cam.data.shift_x, cam.data.shift_y = k * (u0 + u1) / 2, k * (v0 + v1) / 2

    # ── render ───────────────────────────────────────────────────────────────
    def setup_render(self, size, samples=48, scale=1.0):
        s = self.scene
        s.render.engine = "CYCLES"
        c = s.cycles
        c.device, c.samples = "CPU", samples
        c.use_adaptive_sampling, c.adaptive_threshold, c.adaptive_min_samples = True, 0.02, 12
        c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
        c.max_bounces, c.diffuse_bounces, c.glossy_bounces = 6, 3, 3
        c.transmission_bounces, c.transparent_max_bounces = 4, 24
        c.caustics_reflective = c.caustics_refractive = False
        c.sample_clamp_indirect = 4.0
        c.seed, c.use_animated_seed = 7, False  # the same noise in every frame: what does not move, does not flicker
        s.render.film_transparent = True
        s.render.use_persistent_data = True
        s.render.resolution_x, s.render.resolution_y = size
        s.render.resolution_percentage = round(100 * scale)
        s.render.image_settings.file_format = "PNG"
        s.render.image_settings.color_mode = "RGBA"
        s.view_settings.view_transform = "Khronos PBR Neutral"
        s.view_settings.look = "None"
        s.view_settings.exposure = 0.0

    def look(self, name: str) -> None:
        """Show the set unfinished: its bare `mesh`, or all of it in `plaster` under the same lights."""
        dark = self.theme == "dark"
        if name not in self._mats:
            m = self._mats[name] = bpy.data.materials.new(name)
            m.use_nodes = True
            nodes, links = m.node_tree.nodes, m.node_tree.links
            if name == "plaster":
                b = nodes["Principled BSDF"]
                b.inputs["Base Color"].default_value = srgb("#8E99A6" if dark else "#B9C0C9")
                b.inputs["Roughness"].default_value = 0.75
            else:
                nodes.clear()
                out, mix, wire = (nodes.new(f"ShaderNode{n}") for n in ("OutputMaterial", "MixShader", "Wireframe"))
                face, edge = nodes.new("ShaderNodeEmission"), nodes.new("ShaderNodeEmission")
                face.inputs[0].default_value = srgb("#101A26" if dark else "#F3F6F9")
                edge.inputs[0].default_value = srgb(CYAN if dark else "#2A6F8E")
                wire.use_pixel_size, wire.inputs[0].default_value = True, 0.5 if dark else 0.7
                links.new(wire.outputs[0], mix.inputs[0])
                links.new(face.outputs[0], mix.inputs[1])
                links.new(edge.outputs[0], mix.inputs[2])
                links.new(mix.outputs[0], out.inputs[0])
        bpy.context.view_layer.material_override = self._mats[name]
        mesh = name == "mesh"                               # drawn, not lit: no shadow, and lines a denoiser would eat
        self.floor.hide_render = mesh
        self.scene.view_settings.view_transform = "Standard" if mesh else "Khronos PBR Neutral"
        self.scene.cycles.use_denoising = not mesh

    def only(self, x0: float, x1: float) -> None:
        """Render just the strip between `x0` and `x1` (0 is the left border, 1 the right one)."""
        r = self.scene.render
        r.use_border, r.use_crop_to_border = True, False
        r.border_min_x, r.border_max_x = max(0.0, x0), min(1.0, x1)
        r.border_min_y, r.border_max_y = 0.0, 1.0

    def shoot(self, path: Path) -> None:
        self.scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)


def show(o, visible: bool) -> None:
    """Show or hide an object with everything that hangs from it."""
    o.hide_render = not visible
    for child in o.children:
        show(child, visible)


def reach(shoulder, hand, a: float, b: float) -> tuple[float, float]:
    """Two-link arm in a vertical plane: the angles (from the horizontal) of upper arm and forearm.
    `shoulder` and `hand` are (distance, height); the elbow stays up."""
    dx, dz = hand[0] - shoulder[0], hand[1] - shoulder[1]
    d = min(math.hypot(dx, dz), a + b - 1e-4)
    base = math.atan2(dz, dx)
    up = base + math.acos(max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d))))
    ex, ez = shoulder[0] + a * math.cos(up), shoulder[1] + a * math.sin(up)
    return up, math.atan2(hand[1] - ez, hand[0] - ex)


# ── motion helpers ───────────────────────────────────────────────────────────

def ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def back(x: float, s: float = 1.4) -> float:
    """Ease-out that goes a little too far and settles."""
    x = max(0.0, min(1.0, x)) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def span(t: float, a: float, b: float) -> float:
    """How far `t` is between `a` and `b`, clamped to 0–1."""
    return max(0.0, min(1.0, (t - a) / (b - a)))


def bump(t: float, at: float, width: float) -> float:
    """A pulse around `at` on the loop's circle of time."""
    d = abs((t - at + 0.5) % 1.0 - 0.5)
    return ease(1 - d / width) if d < width else 0.0
