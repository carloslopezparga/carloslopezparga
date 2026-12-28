"""Event payouts: the tickets go into the sheet, and each one takes what was agreed: the artist, the venue and the staff."""
import math

import bmesh

from scenes._small import arc, deg, shoot, stand
from studio import CYAN, ORANGE, TAU, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.8
SHARE = (5, 3, 2)            # coins for each one: they are not equal, that is the point
XS = (-0.35, 0.95, 2.1)
FACETS = 20


def mirror_ball(st, radius, loc):
    def fill(bm):
        bmesh.ops.create_uvsphere(bm, u_segments=FACETS, v_segments=11, radius=radius)

    me = st._mesh(("mirror", radius), fill)
    return st._object("mirror", me, "steel", loc)


def build(st):
    stand(st, 5.8, 3.6)
    # the party: a mirror ball on its arch, and the pile of tickets under it
    x = -2.1
    st.tube([(x, 1.05, 0), (x, 1.05, 2.3), (x, 1.0, 2.95), (x, 0.55, 3.0), (x, 0.3, 2.9)], 0.05, "slate")
    st.cyl(0.24, 0.1, "slate", (x, 1.05, 0), r=0.03, base=True)
    st.cyl(0.012, 0.32, "steel", (x, 0.3, 2.6), r=0, n=12, base=True)
    ball = mirror_ball(st, 0.44, (x, 0.3, 2.2))
    st.box((1.0, 0.8, 0.12), "slate", (x, -0.45, 0), r=0.04, base=True)
    tickets = []
    for i in range(3):
        e = st.empty()
        st.box((0.74, 0.4, 0.07), "orange", (0, 0, 0), r=0.02, seg=3, parent=e)
        st.box((0.02, 0.3, 0.02), "chalk", (0.18, 0, 0.034), r=0.005, seg=1, parent=e)
        st.box((0.3, 0.05, 0.02), "chalk", (-0.1, 0, 0.034), r=0.008, seg=1, parent=e)
        tickets.append((e, (x + (i - 1) * 0.05, -0.45 + (1 - i) * 0.04, 0.17 + i * 0.1)))
    # the sheet, with a row for each one and its tabs under it
    s = st.empty((0.6, 0.75, 0.16), (deg(-8), 0, 0))
    st.box((3.5, 0.5, 0.16), "slate", (0.6, 0.8, 0), r=0.05, base=True)
    st.box((3.7, 0.14, 2.35), "chalk", (0, 0, 0), r=0.06, seg=5, base=True, parent=s)
    st.box((3.5, 0.05, 0.28), "slate", (0, -0.065, 1.95), r=0.03, base=True, parent=s)
    st.box((0.9, 0.09, 0.09), "graphite", (-1.1, 0.02, 2.33), r=0.03, parent=s)
    bars = []
    for i, n in enumerate(SHARE):
        z = 1.62 - i * 0.44
        for j, w in enumerate((0.62, 0.62, 0.62)):
            st.box((w, 0.03, 0.3), "stone", (-1.4 + j * 0.7, -0.075, z), r=0.025, seg=2, parent=s)
        st.box((1.12, 0.03, 0.3), "graphite", (1.14, -0.075, z), r=0.025, seg=2, parent=s)
        long = 0.2 * n
        pivot = st.empty((0.64, -0.1, z), parent=s)
        st.box((long, 0.04, 0.16), st.glow(CYAN, 1.2), (long / 2, 0, 0), r=0.02, seg=2, parent=pivot)
        bars.append(pivot)
    for j in range(3):
        st.box((0.5, 0.1, 0.16), "bone" if j else "cyan_deep", (-1.4 + j * 0.56, -0.05, 0.16), r=0.03, seg=2, parent=s)
    # the three of them, each with a tray
    for i, px in enumerate(XS):
        st.cyl(0.42, 0.12, "slate", (px, -0.95, 0), r=0.04, base=True)
        st.cyl(0.36, 0.03, "bone", (px, -0.95, 0.11), r=0.01, base=True)
    mic = st.empty((XS[0] + 0.02, -0.36, 0))
    st.cyl(0.24, 0.07, "bone", (0, 0, 0), r=0.025, n=64, base=True, parent=mic)
    st.cyl(0.035, 0.6, "steel", (0, 0, 0.05), r=0.005, n=24, base=True, parent=mic)
    head = st.empty((0, 0, 0.68), (deg(52), 0, deg(18)), parent=mic)
    st.cyl(0.07, 0.4, "bone", (0, 0, 0), r=0.015, r2=0.115, n=40, parent=head)
    st.ball(0.165, "steel", (0, 0, 0.27), sub=3, parent=head)
    st.torus(0.14, 0.028, "orange", (0, 0, 0.19), parent=head)
    door = st.empty((XS[1] - 0.05, -0.35, 0))
    st.box((0.56, 0.22, 0.74), "bone", (0, 0, 0), r=0.03, base=True, parent=door)
    st.box((0.26, 0.05, 0.46), "graphite", (0, -0.1, 0), r=0.02, base=True, parent=door)
    st.box((0.66, 0.34, 0.09), "orange", (0, -0.05, 0.56), r=0.03, base=True, parent=door)
    who = st.empty((XS[2] + 0.02, -0.33, 0))
    st.cyl(0.23, 0.46, "bone", (0, 0, 0), r=0.05, r2=0.13, n=48, base=True, parent=who)
    st.ball(0.16, "bone", (0, 0, 0.6), sub=3, parent=who)
    st.cyl(0.175, 0.07, "orange", (0, 0, 0.7), r=0.02, n=48, base=True, parent=who)
    coins = []
    for i, n in enumerate(SHARE):
        for j in range(n):
            coins.append((st.cyl(0.27, 0.085, "cyan", r=0.022, n=48), i, j))
    shoot(st, (0, 0, 1.15))

    def pose(t):
        ball.rotation_euler = (0, 0, TAU * t * 6 / FACETS)
        press = 0.0
        for i, (e, at) in enumerate(reversed(tickets)):
            a = 0.03 + i * 0.09
            k = span(t, a, a + 0.15)
            slot = (-0.5, 0.75, 2.62)
            p = arc(at, slot, ease(min(1, k / 0.8)), 0.55)
            sink = ease(span(k, 0.8, 1.0))
            e.location = (p[0], p[1] + 0.03 * sink, p[2] - 0.45 * sink)
            e.rotation_euler = (deg(82) * ease(span(k, 0.3, 0.8)), 0, 0)
            grow = back(span(t, 0.9 + i * 0.02, 0.97 + i * 0.01))
            if t > 0.88:
                e.location, e.rotation_euler = at, (0, 0, 0)
                e.scale = (max(0.01, grow),) * 3
                show(e, grow > 0.02)
            else:
                e.scale = (1, 1, 1)
                show(e, sink < 0.95)
            press += bump(t, a + 0.15, 0.035)
        s.location = (0.6, 0.75, 0.16 - 0.035 * press)
        for i, pivot in enumerate(bars):
            k = ease(span(t, 0.2 + i * 0.06, 0.32 + i * 0.06)) * (1 - ease(span(t, 0.9, 0.97)))
            pivot.scale = (max(0.001, k), 1, 1)
            show(pivot, k > 0.01)
        for o, i, j in coins:
            a = 0.36 + i * 0.05 + j * 0.055
            k = span(t, a, a + 0.12)
            start, end = (XS[i], 0.45, 0.62), (XS[i], -0.95, 0.17 + j * 0.092)
            p = arc(start, end, k, 0.42)
            o.location = p
            o.rotation_euler = (deg(360) * ease(k) if 0 < k < 1 else 0, 0, 0)
            sink = 0.6 * ease(span(t, 0.89, 0.99))          # the tray takes them in
            o.location.z -= sink
            show(o, k > 0 and o.location.z > 0.05)

    return pose
