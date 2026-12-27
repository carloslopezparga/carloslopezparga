"""CoolEvolve: the air loop of a data hall. Cold air in, hot air out, and the controller that drives it,
written as code you can read."""
import math
import random

from studio import TAU, bump

SIZE = (1600, 800)
FRAMES = 60
LANES = (-1.65, -0.55, 0.55, 1.65)
N = 26                       # beads per lane; the loop advances them SHIFT places
SHIFT = 2


def loop_path():
    """The way of the air in the vertical plane: along the floor, through the racks, up, and back overhead."""
    pts = [(-2.5, 0.42), (1.55, 0.42)]
    pts += [(1.55 + 0.45 * math.sin(a), 0.87 - 0.45 * math.cos(a)) for a in (i * math.pi / 2 / 6 for i in range(1, 7))]
    pts += [(2.35, 1.25), (3.55, 1.45)]
    pts += [(3.55 + 0.75 * math.sin(a), 2.2 - 0.75 * math.cos(a)) for a in (i * math.pi / 8 for i in range(1, 9))]
    pts += [(3.2, 2.98), (-3.2, 2.98)]
    pts += [(-3.2 - 0.55 * math.sin(a), 2.43 + 0.55 * math.cos(a)) for a in (i * math.pi / 2 / 6 for i in range(1, 7))]
    pts += [(-3.75, 1.0), (-3.2, 0.42)]
    return pts


def sampler(pts):
    P = pts + [pts[0]]
    d = [0.0]
    for (x0, z0), (x1, z1) in zip(P, P[1:]):
        d.append(d[-1] + math.hypot(x1 - x0, z1 - z0))

    def at(u):
        s = (u % 1) * d[-1]
        for i in range(len(P) - 1):
            if s <= d[i + 1]:
                k = (s - d[i]) / (d[i + 1] - d[i] or 1)
                return P[i][0] + k * (P[i + 1][0] - P[i][0]), P[i][1] + k * (P[i + 1][1] - P[i][1])
        return P[-1]

    return at


def build(st):
    rnd = random.Random(3)
    st.box((10.6, 6.6, 0.3), "slab", (0, -0.35, -0.3), r=0.14, seg=6, base=True)
    # raised floor of the cold aisle, with its perforated tiles
    for i in range(4):
        for j, y in enumerate(LANES):
            st.box((0.98, 1.02, 0.12), "slab2", (-1.95 + i * 1.03, y, 0), r=0.025, base=True)
            for k in range(3):
                st.box((0.66, 0.07, 0.02), st.glow("#3FD0E0", 0.9), (-1.95 + i * 1.03, y - 0.24 + k * 0.24, 0.115), r=0.005,
                       seg=1, base=True)

    # racks
    leds = []
    for j, y in enumerate(LANES):
        st.box((1.25, 1.0, 2.5), "graphite", (2.55, y, 0), r=0.05, base=True)
        st.box((0.05, 0.86, 2.3), "slate", (1.915, y, 0.1), r=0.02, base=True)
        for u in range(9):
            z = 0.2 + u * 0.245
            st.box((0.06, 0.78, 0.19), "graphite", (1.89, y, z), r=0.02, seg=2, base=True)
            for k in range(3):
                key = f"led{rnd.randrange(8)}"
                m = st.glow("#3FD0E0" if rnd.random() < 0.8 else "#FF6A2B", 1.5, key=key)
                st.box((0.03, 0.05, 0.05), m, (1.855, y - 0.3 + k * 0.09, z + 0.095), r=0.01, seg=2)
                leds.append((m, int(key[3:])))
    st.box((1.36, 4.5, 0.1), "bone", (2.55, 0, 2.5), r=0.03, base=True)
    for k in range(5):
        st.box((0.86, 0.05, 0.07), "slate", (2.55, -2.155, 0.5 + k * 0.17), r=0.02, seg=2, base=True)
    st.box((0.5, 0.05, 0.2), "orange", (2.55, -2.155, 1.75), r=0.03, base=True)

    # cooling unit: it breathes the hot air in from above and gives it back cold along the floor
    ux = -3.75
    st.box((1.9, 4.6, 2.3), "bone", (ux, 0, 0), r=0.13, seg=6, base=True)
    st.box((0.1, 4.1, 0.5), "graphite", (ux + 0.93, 0, 0.16), r=0.04, base=True)
    st.box((1.96, 4.66, 0.12), "slate", (ux, 0, 2.3), r=0.04, base=True)
    fans = []
    for y in (-1.15, 1.15):
        st.cyl(0.84, 0.08, "graphite", (ux, y, 2.42), r=0.02, n=96, base=True)
        st.torus(0.86, (0.07, 0.1, 0.03), "bone", (ux, y, 2.5), n=96, square=True)
        f = st.empty((ux, y, 2.56))
        for i in range(7):
            a = TAU * i / 7
            st.box((0.58, 0.34, 0.03), "cyan", (0.46 * math.cos(a), 0.46 * math.sin(a), 0), (0.5, 0, a), r=0.014, seg=3,
                   parent=f)
        st.cyl(0.18, 0.14, "steel", parent=f)
        fans.append(f)
    # its panel, on the side that faces us
    st.box((1.3, 0.05, 0.72), "graphite", (ux, -2.31, 1.28), r=0.04, base=True)
    dial = [st.box((0.1, 0.04, 0.42), st.glow("#3FD0E0", 1.6), (ux - 0.44 + i * 0.176, -2.34, 1.64), r=0.015, seg=2)
            for i in range(6)]
    for i in range(6):
        st.box((1.3, 0.04, 0.05), "stone", (ux, -2.31, 0.32 + i * 0.13), r=0.015, seg=2, base=True)

    # the controller: a page of code
    page = st.empty((-0.25, -2.75, 0), (math.radians(-16), 0, math.radians(-16)))
    st.box((3.5, 0.12, 1.75), "graphite", (0, 0, 0.04), r=0.05, base=True, parent=page)
    st.box((3.5, 0.13, 0.2), "slate", (0, 0, 1.59), r=0.05, base=True, parent=page)
    for i, c in enumerate(("orange", "brass", "cyan")):
        st.ball(0.045, c, (-1.58 + i * 0.15, -0.07, 1.69), sub=3, parent=page)
    code = [(0, [(0.5, "c"), (0.9, "b"), (0.4, "o")]), (1, [(0.35, "o"), (0.8, "b")]), (2, [(0.7, "b"), (0.3, "c"), (0.5, "b")]),
            (2, [(0.4, "c"), (0.9, "b")]), (1, [(0.45, "o"), (0.55, "b"), (0.35, "c")]), (2, [(0.9, "b"), (0.35, "o")]),
            (0, [(0.55, "c"), (0.6, "b")])]
    color = {"c": "#3FD0E0", "b": "#C9D3DE", "o": "#FF6A2B"}
    lines = []
    for r, (indent, words) in enumerate(code):
        x = -1.52 + indent * 0.22
        z = 1.42 - r * 0.195
        for w, c in words:
            m = st.glow(color[c], 0.8, key=f"code{r}{c}")
            st.box((w, 0.03, 0.075), m, (x + w / 2, -0.07, z), r=0.014, seg=2, parent=page)
            lines.append((m, r, {"c": 1.0, "b": 0.75, "o": 1.0}[c]))
            x += w + 0.09
    cursor = st.box((3.36, 0.02, 0.15), st.glow("#1C5560", 0.5), (0, -0.063, 1.42), r=0.02, seg=2, parent=page)

    # the air
    at = sampler(loop_path())
    beads = []
    for j, y in enumerate(LANES):
        for i in range(N):
            cold, hot = st.ball(0.125, "cyan", sub=4), st.ball(0.125, "orange", sub=4)
            beads.append((cold, hot, y, (i + (j % 2) * 0.5) / N))

    st.rig(radius=7, target=(0, 0, 1.2), floor=-0.3)
    st.camera(target=(-0.15, -0.2, 0.98), azimuth=-31, elevation=27, distance=35.5, lens=84, fstop=2.8,
              focus=(-0.6, -2.2, 1.0))

    def pose(t):
        for cold, hot, y, u in beads:
            x, z = at(u + t * SHIFT / N)
            inside = (1.95 < x < 3.15 and z < 2.3) or (x < -2.85 and z < 2.5)
            is_hot = x > 2.5 or z > 2.0
            for b, on in ((cold, not is_hot), (hot, is_hot)):
                b.location = (x, y, z)
                b.hide_render = inside or not on
        for i, f in enumerate(fans):
            f.rotation_euler = (0, 0, (1 if i else -1) * t * TAU * 5 / 7)
        for i, d in enumerate(dial):
            d.scale = (1, 1, 0.35 + 0.65 * (0.5 + 0.5 * math.sin(TAU * (t - i / 6))))
        for m, k in leds:
            st.set_glow(m, 0.5 + 2.2 * bump(t * 2 % 1, k / 8, 0.22))
        row = t * len(code)
        active = int(row)
        for m, r, base in lines:
            st.set_glow(m, base * (1.9 if r == active else 0.75))
        cursor.location.z = 1.42 - active * 0.195

    return pose
