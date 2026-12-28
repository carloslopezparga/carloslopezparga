"""Email summary: three blocks joined by cables, the way n8n draws them. The day's email goes in, one summary comes out."""
import math

from scenes._small import deg, shoot, stand
from studio import CYAN, ORANGE, TAU, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.8
MAIL = 6
XS = (-1.9, 0.0, 1.9)


def envelope(st, parent, w=0.62, h=0.42, body="orange", flap="chalk"):
    """Lying down, facing up."""
    st.box((w, h, 0.07), body, (0, 0, 0), r=0.025, seg=3, parent=parent)
    st.extrude([(-w * 0.46, h * 0.44), (w * 0.46, h * 0.44), (0, -h * 0.1)], 0.02, flap, (0, 0, 0.04), r=0.004, parent=parent)


def build(st):
    stand(st, 5.9, 3.0)
    nodes = []
    for x in XS:
        n = st.empty((x, 0.15, 0.1))
        st.box((1.2, 0.72, 0.1), "slate", (x, 0.15, 0), r=0.035, base=True)
        st.box((1.12, 0.6, 1.12), "bone", (0, 0, 0), r=0.16, seg=6, base=True, parent=n)
        st.box((0.86, 0.05, 0.86), "graphite", (0, -0.285, 0.13), r=0.11, seg=5, base=True, parent=n)
        nodes.append(n)
    # what each block does: collect, think, leave
    a, b, c = nodes
    icon = st.empty((0, -0.33, 0.56), (math.pi / 2, 0, 0), parent=a)
    st.box((0.54, 0.38, 0.05), "orange", (0, 0, 0), r=0.03, seg=3, parent=icon)
    st.tube([(-0.24, 0.15, 0.04), (0, -0.04, 0.04), (0.24, 0.15, 0.04)], 0.022, "chalk", parent=icon, smooth=False)
    star = st.empty((0, -0.33, 0.56), (math.pi / 2, 0, 0), parent=b)
    shine = st.glow(CYAN, 0.8, key="star")
    point = [(0.3 * k * math.cos(TAU * i / 8), 0.3 * k * math.sin(TAU * i / 8)) for i, k in enumerate((1, 0.3) * 4)]
    st.extrude(point, 0.06, shine, (0, 0, 0), r=0.012, parent=star)
    small = [(0.12 * k * math.cos(TAU * i / 8), 0.12 * k * math.sin(TAU * i / 8)) for i, k in enumerate((1, 0.32) * 4)]
    st.extrude(small, 0.05, shine, (0.26, 0.25, 0), r=0.006, parent=star)
    icon = st.empty((0, -0.33, 0.56), (math.pi / 2, 0, 0), parent=c)
    st.tube([(-0.26, 0.12, 0), (-0.26, -0.18, 0), (0.26, -0.18, 0), (0.26, 0.12, 0)], 0.028, "chalk", parent=icon, smooth=False)
    st.tube([(0, 0.24, 0), (0, -0.05, 0)], 0.028, st.glow(CYAN, 1.2), parent=icon, smooth=False)
    st.tube([(-0.12, 0.07, 0), (0, -0.06, 0), (0.12, 0.07, 0)], 0.028, st.glow(CYAN, 1.2), parent=icon, smooth=False)
    # the mouth of the first one, and the tray of the last one
    for y in (-0.29, 0.29):
        st.box((1.0, 0.07, 0.34), "slate", (0, y, 1.08), r=0.03, base=True, parent=a)
    for x in (-0.465, 0.465):
        st.box((0.07, 0.6, 0.34), "slate", (x, 0, 1.08), r=0.03, base=True, parent=a)
    st.box((0.9, 0.54, 0.02), "graphite", (0, 0, 1.12), r=0, base=True, parent=a)
    st.box((1.0, 0.5, 0.08), "slate", (0, 0, 1.1), r=0.03, base=True, parent=c)
    st.box((0.86, 0.36, 0.04), "graphite", (0, 0, 1.15), r=0.02, base=True, parent=c)
    # the cables, with a plug at each end
    paths = []
    for x0, x1 in ((XS[0], XS[1]), (XS[1], XS[2])):
        p, q = (x0 + 0.56, 0.15, 0.66), (x1 - 0.56, 0.15, 0.66)
        for x, d in ((p[0], 1), (q[0], -1)):
            st.cyl(0.11, 0.1, "slate", (x + 0.03 * d, 0.15, 0.66), (0, math.pi / 2, 0), r=0.02, n=40)
        st.tube([p, q], 0.035, "steel", smooth=False)
        paths.append((p, q))
    bits = [st.ball(0.1, st.glow(ORANGE, 1.6), sub=3) for _ in range(4)]
    word = st.ball(0.13, st.glow(CYAN, 1.8), sub=3)
    mail = []
    for i in range(MAIL):
        e = st.empty()
        envelope(st, e)
        mail.append(e)
    card = st.empty(parent=c)
    st.box((0.82, 0.07, 1.0), "cyan", (0, 0, 0), r=0.04, seg=4, base=True, parent=card)
    for i, long in enumerate((0.36, 0.58, 0.58, 0.44)):
        st.box((long, 0.02, 0.07), "chalk", (-(0.58 - long) / 2, -0.04, 0.8 - i * 0.18), r=0.012, seg=2, parent=card)
    pile = [(-2.35 + 0.42 * (i % 3), -0.95 + 0.06 * (i % 2), 0.05 + 0.08 * (i // 3) + 0.004 * i, deg((-14, 9, 22, 12, -8, 3)[i])) for i in range(MAIL)]
    shoot(st, (0, 0, 1.0))

    def pose(t):
        for i, e in enumerate(reversed(mail)):
            at = pile[MAIL - 1 - i]
            s = 0.02 + i * 0.055
            k = span(t, s, s + 0.16)
            up, over, into = ease(span(k, 0, 0.55)), ease(span(k, 0.3, 0.75)), span(k, 0.68, 1) ** 2
            e.location = (at[0] + (XS[0] - at[0]) * over, at[1] + (0.15 - at[1]) * over, at[2] + (1.98 - at[2]) * up - 0.72 * into)
            e.rotation_euler = (deg(-24) * math.sin(math.pi * up), 0, at[3] * (1 - over))
            grow = back(span(t, 0.88 + i * 0.012, 0.95 + i * 0.008))
            size = 1.0
            if t > 0.86:
                e.location, e.rotation_euler, size = at[:3], (0, 0, at[3]), max(0.01, grow)
            e.scale = (size,) * 3
            show(e, grow > 0.02 if t > 0.86 else into < 0.98)
        gulp = sum(bump(t, 0.02 + i * 0.055 + 0.15, 0.03) for i in range(MAIL))
        nodes[0].scale = (1 + 0.02 * gulp, 1 + 0.02 * gulp, 1 - 0.03 * gulp)
        for i, o in enumerate(bits):
            s = 0.24 + i * 0.06
            k = span(t, s, s + 0.12)
            p, q = paths[0]
            o.location = tuple(u + (v - u) * k for u, v in zip(p, q))
            show(o, 0 < k < 1)
        think = ease(span(t, 0.32, 0.4)) * (1 - ease(span(t, 0.58, 0.66)))
        star.rotation_euler = (math.pi / 2, TAU * ease(span(t, 0.32, 0.66)), 0)
        star.scale = (1 + 0.14 * think,) * 3
        st.set_glow(shine, 0.5 + 2.2 * think)
        nodes[1].scale = (1 + 0.012 * think * math.sin(TAU * t * 9),) * 3
        k = span(t, 0.6, 0.71)
        p, q = paths[1]
        word.location = tuple(u + (v - u) * ease(k) for u, v in zip(p, q))
        show(word, 0 < k < 1)
        up = back(span(t, 0.7, 0.79)) * (1 - ease(span(t, 0.92, 0.985)))
        card.location = (0, 0, 1.17 - 0.98 * (1 - min(1, up)) + 0.98 * max(0, up - 1) * 0.25)
        show(card, up > 0.02)
        hop = bump(t, 0.715, 0.03)
        nodes[2].scale = (1 + 0.02 * hop, 1 + 0.02 * hop, 1 - 0.03 * hop)

    return pose
