"""Motion Forge: one scene, one timeline, two outputs. The object turns on its plinth, and the web page and the reel
show the same instant of it, because the same playhead drives all three."""
import math

from studio import TAU, bump

SIZE = (1600, 800)
FRAMES = 60


def core(st, size=1.0, loc=(0, 0, 0), parent=None):
    """The object: a faceted core inside two rings."""
    e = st.empty(loc, parent=parent)
    spin = st.empty(parent=e)
    b = st.ball(0.62 * size, "orange", sub=1, parent=spin)
    for f in b.data.polygons:
        f.use_smooth = False
    st.ball(0.36 * size, "brass", sub=3, parent=spin)
    rings = []
    for radius, mat, studs in ((0.95, "steel", 6), (1.22, "cyan", 4)):
        r = st.empty(parent=e)
        inner = st.empty(parent=r)
        st.torus(radius * size, (0.055 * size, 0.08 * size, 0.02 * size), mat, square=True, parent=inner)
        for i in range(studs):
            a = TAU * i / studs
            st.ball(0.1 * size, "bone", (radius * size * math.cos(a), radius * size * math.sin(a), 0), sub=3, parent=inner)
        rings.append((r, inner, studs))
    return spin, rings


def turn(obj, t):
    spin, rings = obj
    spin.rotation_euler = (0.35, 0.2, t * TAU)
    for k, (r, inner, studs) in enumerate(rings):
        sign = 1 if k else -1
        r.rotation_euler = (0.5 + 0.35 * math.sin(TAU * t + k * 2), 0.45 * math.cos(TAU * t + k), 0)
        inner.rotation_euler = (0, 0, sign * t * TAU * (1 if k else 2) / studs)


def build(st):
    st.box((11.2, 5.8, 0.3), "slab", (0, 0, -0.3), r=0.14, seg=6, base=True)
    # the scene
    st.cyl(1.35, 0.26, "bone", (0, 0.55, 0), r=0.06, n=128, base=True)
    st.cyl(1.05, 0.12, "slate", (0, 0.55, 0.26), r=0.03, n=128, base=True)
    st.torus(1.2, 0.035, st.glow("#3FD0E0", 2.5), (0, 0.55, 0.28), n=128)
    main = core(st, 1.0, (0, 0.55, 1.95))

    # output 1: a web page
    web = st.empty((-3.5, 0.35, 0), (0, 0, math.radians(24)))
    st.box((3.3, 0.2, 2.3), "bone", (0, 0, 0.42), r=0.09, base=True, parent=web)
    st.box((3.04, 0.06, 1.76), "graphite", (0, -0.1, 0.55), r=0.03, base=True, parent=web)
    for i, c in enumerate(("orange", "brass", "cyan")):
        st.ball(0.055, c, (-1.42 + i * 0.18, -0.11, 2.53), sub=3, parent=web)
    st.box((1.7, 0.04, 0.12), "stone", (0.35, -0.1, 2.47), r=0.04, base=True, parent=web)
    st.box((0.9, 0.5, 0.42), "slate", (0, 0.05, 0), r=0.06, base=True, parent=web)
    st.box((0.95, 0.03, 0.13), st.glow("#E8EEF4", 0.7), (-0.88, -0.14, 1.72), r=0.02, seg=2, parent=web)
    st.box((0.7, 0.03, 0.07), st.glow("#7F8E9E", 0.5), (-1.0, -0.14, 1.5), r=0.015, seg=2, parent=web)
    st.box((0.44, 0.03, 0.16), st.glow("#3FD0E0", 1.4), (-1.13, -0.14, 1.22), r=0.03, seg=2, parent=web)
    small = core(st, 0.46, (0.62, -0.42, 1.42), web)

    # output 2: a reel
    tel = st.empty((3.45, 0.2, 0), (0, 0, math.radians(-22)))
    st.box((1.55, 0.18, 2.8), "graphite", (0, 0, 0.3), r=0.085, seg=6, base=True, parent=tel)
    st.box((1.62, 0.12, 2.87), "steel", (0, 0.02, 0.265), r=0.058, seg=6, base=True, parent=tel)
    st.box((1.36, 0.04, 2.56), "rubber", (0, -0.085, 0.42), r=0.018, base=True, parent=tel)
    st.box((0.9, 0.55, 0.36), "bone", (0, 0.05, 0), r=0.06, base=True, parent=tel)
    st.box((0.86, 0.03, 0.14), st.glow("#E8EEF4", 0.7), (0, -0.115, 1.12), r=0.02, seg=2, parent=tel)
    st.box((0.6, 0.03, 0.075), st.glow("#7F8E9E", 0.5), (0, -0.115, 0.92), r=0.015, seg=2, parent=tel)
    st.box((1.16, 0.03, 0.035), st.glow("#3B4A5A", 0.3), (0, -0.115, 0.6), r=0.01, seg=1, parent=tel)
    bar = st.box((1.16, 0.035, 0.035), st.glow("#FF6A2B", 1.6), (0, -0.12, 0.6), r=0.01, seg=1, parent=tel)
    phone = core(st, 0.44, (0, -0.38, 2.0), tel)

    # the timeline that drives them
    ty = -2.15
    st.box((8.6, 0.8, 0.22), "bone", (0, ty, 0), r=0.07, base=True)
    st.box((7.8, 0.12, 0.05), "graphite", (0, ty, 0.2), r=0.02, base=True)
    for i in range(33):
        st.box((0.025, 0.2 if i % 4 == 0 else 0.11, 0.02), "slate", (-3.84 + i * 0.24, ty - 0.27, 0.215), r=0.004, seg=1,
               base=True)
    keys = []
    for i, at in enumerate((0.1, 0.27, 0.42, 0.66, 0.84)):
        m = st.glow("#FF6A2B", 0.3, key=f"k{i}")
        st.box((0.24, 0.24, 0.16), m, (-3.84 + at * 7.68, ty, 0.24), (0, 0, math.pi / 4), r=0.03, base=True)
        keys.append((m, at))
    for s in (-1, 1):
        st.box((0.5, 0.86, 0.62), "slate", (s * 4.12, ty, 0), r=0.08, base=True)
    head = st.empty((0, ty, 0))
    st.box((0.09, 0.62, 0.1), "cyan", (0, 0, 0.42), r=0.03, base=True, parent=head)
    for s in (-1, 1):
        st.box((0.09, 0.07, 0.32), "cyan", (0, s * 0.29, 0.2), r=0.02, base=True, parent=head)

    st.rig(radius=7, target=(0, 0, 1.2), floor=-0.3)
    st.camera(target=(0, -0.2, 1.12), azimuth=-10, elevation=20, distance=35, lens=86, fstop=2.8, focus=(0, -0.1, 1.6))

    def pose(t):
        for o in (main, small, phone):
            turn(o, t)
        x = -4.15 + 8.3 * t
        head.location.x = x
        bar.scale.x = max(0.02, t)
        bar.location.x = -0.58 * (1 - max(0.02, t))
        for m, at in keys:
            st.set_glow(m, 0.25 + 3 * bump(t, (at * 7.68 - 3.84 + 4.15) / 8.3, 0.07))

    return pose
