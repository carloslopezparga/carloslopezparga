"""Quant Vol Stack: the fitted model itself, as a sculpture.

Every sheet is the repository's Student-t for one horizon, from 3 to 14 minutes before the close, with the tail index
and the scale of `models/model.json` in carloslopezparga/quant-vol-stack (last fit, November 2026) and the variance of a
constant-volatility minute under the 60-second TWAP rule (tau - 60 + 20 s). All sheets enclose the same area, so what
you see is real: the longer the horizon, the flatter and wider. The price to beat splits each one into Up and Down.
"""
import math

from studio import TAU, bump

SIZE = (1600, 800)
FRAMES = 60
NU = {3: 3.8430, 4: 3.9352, 5: 4.0001, 6: 4.0762, 7: 4.1340, 8: 4.1668, 9: 4.1900, 10: 4.2039, 11: 4.2088, 12: 4.2234,
      13: 4.2277, 14: 4.2252}
C = {3: 1.6223, 4: 1.6094, 5: 1.6010, 6: 1.5947, 7: 1.5860, 8: 1.5778, 9: 1.5732, 10: 1.5658, 11: 1.5624, 12: 1.5582,
     13: 1.5534, 14: 1.5501}
X0, DX, HALF = -2.35, 0.5, 4.1
STRIKE = 0.0


def scale(m):
    return C[m] * math.sqrt((m * 60 - 40) * (NU[m] - 2) / NU[m])


def pdf(m, y, unit):
    s, nu = scale(m) * unit, NU[m]
    k = math.gamma((nu + 1) / 2) / (math.gamma(nu / 2) * math.sqrt(nu * math.pi) * s)
    return k * (1 + (y / s) ** 2 / nu) ** (-(nu + 1) / 2)


def build(st):
    st.box((8.3, 9.4, 0.3), "slab", (0, 0, -0.3), r=0.14, seg=6, base=True)
    st.box((7.4, 8.7, 0.1), "slab2", (0.3, 0, 0), r=0.04, base=True)
    ms = sorted(NU)
    unit = 1.3 / scale(max(ms))                                  # price units on the table
    top = 3.5 / pdf(3, 0, unit)
    glows = []
    for i, m in enumerate(ms):
        x = X0 + i * DX
        up, down = [], []
        n = 48
        for j in range(n + 1):
            y = HALF * j / n
            up.append((y, 0.1 + top * pdf(m, y, unit)))
            down.append((-y, 0.1 + top * pdf(m, y, unit)))
        for side, color, pts in (("up", "#3FD0E0", up), ("down", "#FF6A2B", down)):
            ring = [(0.0, 0.0), *pts, (pts[-1][0], 0.0)]
            mat = st.acrylic(color, 0.62, 0.16, 0.12, key=f"{side}{m}")
            glows.append((mat, i))
            o = st.extrude(ring, 0.07, mat, (x, STRIKE, 0.1), (math.pi / 2, 0, math.pi / 2), r=0.012)
            o.location.y += 0.012 if side == "up" else -0.012
        st.box((0.16, 2 * HALF + 0.3, 0.07), "graphite", (x, 0, 0.1), r=0.02, base=True)

    # the price to beat: one steel rail through every sheet
    st.box((DX * len(ms) + 1.9, 0.05, 0.12), "bone", (0.1, 0, 0.16), r=0.02, base=True)

    # now: a post on the left that every path leaves from
    px = -3.75
    st.cyl(0.36, 0.14, "bone", (px, 0, 0.1), r=0.04, base=True)
    st.cyl(0.08, 0.9, "steel", (px, 0, 0.2), n=32, base=True)
    core = st.glow("#FFFFFF", 1.5, key="now")
    st.ball(0.2, core, (px, 0, 1.12))

    # beads rolling over the sheets along lines of equal probability: each one keeps its quantile
    # while the distribution opens up under it
    beads = []
    PER = 6
    for k, q in enumerate((-2.7, -1.6, -0.8, -0.27, 0.27, 0.8, 1.6, 2.7)):
        pts = [(px, 0.0, 1.12)]
        for i, m in enumerate(ms):
            y = q * scale(m) * unit * 0.72
            pts.append((X0 + i * DX, y, 0.2 + top * pdf(m, y, unit)))
        pts.append((X0 + len(ms) * DX, y * 1.04, 0.16))
        for i in range(PER):
            beads.append((st.ball(0.1, "chalk", sub=4), pts, (i + (k * 0.37) % 1) / PER))

    def along(pts, u):
        f = u * (len(pts) - 1)
        i = min(int(f), len(pts) - 2)
        a, b, k = pts[i], pts[i + 1], f - i
        return tuple(p + (q - p) * k for p, q in zip(a, b))

    st.rig(radius=7, target=(0, 0, 0.9), floor=-0.3)
    st.camera(target=(0.1, -0.05, 0.78), azimuth=-71, elevation=23, distance=36, lens=86, fstop=3.4, focus=(-1.6, -0.6, 1.0))

    def pose(t):
        for bead, pts, u in beads:
            v = (u + t / PER) % 1
            bead.location = along(pts, v)
            grow = min(1.0, v / 0.07, (1 - v) / 0.07)
            bead.scale = (max(0.02, grow),) * 3
        for mat, i in glows:
            st.set_glow(mat, 0.08 + 0.55 * bump(t, (0.12 + i * 0.055) % 1, 0.16))
        st.set_glow(core, 1.0 + 2.5 * bump(t, 0.0, 0.16))

    return pose
