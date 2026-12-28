"""Weekly project report: the notes of each team go in, one letter comes out, and on Monday it sends itself."""
import math

from scenes._small import arc, deg, leaf, shoot, stand
from studio import CYAN, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.66
NOTES = 3


def build(st):
    stand(st, 5.6, 3.3)
    # the machine: a slot on top, a little screen, and a mouth on its right
    m = st.empty((-0.6, -0.1, 0))
    st.box((1.5, 1.35, 1.3), "bone", (0, 0, 0), r=0.1, seg=5, base=True, parent=m)
    st.box((1.56, 1.41, 0.12), "slate", (0, 0, 0), r=0.04, base=True, parent=m)
    st.box((0.95, 0.3, 0.05), "graphite", (0, 0.05, 1.3), r=0.02, parent=m)
    st.box((1.06, 0.06, 0.62), "graphite", (-0.05, -0.67, 0.42), r=0.04, base=True, parent=m)
    bars = [st.box((0.13, 0.05, 0.4), st.glow(CYAN, 1.2), (-0.4 + i * 0.175, -0.7, 0.55), r=0.025, base=True, parent=m)
            for i in range(5)]
    st.box((0.08, 0.98, 0.62), "graphite", (0.74, 0, 0.2), r=0.03, base=True, parent=m)
    # a tray with the notes that wait
    st.box((1.0, 1.15, 0.1), "slate", (-2.1, -0.5, 0), r=0.04, base=True)
    notes = []
    for i in range(NOTES):
        e = st.empty()
        st.box((0.66, 0.05, 0.56), "orange", (0, 0, 0), r=0.02, seg=3, parent=e)
        for j, long in enumerate((0.44, 0.3)):
            st.box((long, 0.02, 0.06), "chalk", (-(0.44 - long) / 2, -0.03, 0.1 - j * 0.16), r=0.008, seg=1, parent=e)
        notes.append((e, (-2.1, -0.88 + i * 0.36, 0.42)))
    # the belt to the letter box
    st.box((1.9, 0.98, 0.16), "slate", (1.12, -0.1, 0), r=0.05, base=True)
    st.box((1.82, 0.8, 0.06), "rubber", (1.12, -0.1, 0.14), r=0.025, base=True)
    letter = st.empty()
    st.box((0.86, 0.62, 0.09), "cyan", (0, 0, 0), r=0.03, base=True, parent=letter)
    flap = st.empty((0, 0.31, 0.1), parent=letter)
    st.extrude([(-0.42, 0), (0.42, 0), (0, -0.4)], 0.03, "cyan_deep", (0, 0, 0), r=0.008, parent=flap)
    seal = st.cyl(0.075, 0.04, "chalk", (0, -0.05, 0.125), r=0.012, n=32, parent=letter)
    # the letter box, with its little flag
    b = st.empty((2.2, -0.1, 0))
    st.cyl(0.09, 0.3, "steel", (0, 0, 0), r=0.01, n=32, base=True, parent=b)
    arch = [(-0.46, 0)] + [(-0.46 * math.cos(a * math.pi / 14), 0.5 + 0.46 * math.sin(a * math.pi / 14)) for a in range(15)] + [(0.46, 0)]
    st.extrude(arch, 0.86, "bone", (0.1, 0, 0.24), (math.pi / 2, 0, math.pi / 2), r=0.03, parent=b)
    st.box((0.05, 0.66, 0.4), "graphite", (-0.335, 0, 0.36), r=0.02, base=True, parent=b)
    flag = st.empty((0.12, -0.52, 0.62), parent=b)
    st.box((0.06, 0.05, 0.6), "steel", (0, 0, 0), r=0.015, base=True, parent=flag)
    st.box((0.32, 0.05, 0.22), "orange", (0.13, 0, 0.42), r=0.02, base=True, parent=flag)
    # the week: five days, and the first one lights up
    w = st.empty((1.12, 1.12, 0), (deg(-10), 0, 0))
    for x in (-0.8, 0.8):
        st.box((0.12, 0.12, 0.62), "slate", (x, 0.04, 0), r=0.03, base=True, parent=w)
    st.box((2.5, 0.12, 1.45), "chalk", (0, 0, 0.55), r=0.05, seg=4, base=True, parent=w)
    st.box((2.5, 0.14, 0.28), "slate", (0, -0.005, 1.74), r=0.05, base=True, parent=w)
    for i in range(10):
        st.box((0.34, 0.03, 0.34), "stone", (-0.94 + (i % 5) * 0.47, -0.065, 1.36 - (i // 5) * 0.46), r=0.03, seg=3, parent=w)
    monday = st.box((0.38, 0.05, 0.38), st.glow(CYAN, 1.3), (-0.94, -0.075, 1.36), r=0.03, seg=3, parent=w)
    shoot(st, (0, 0, 0.95))

    def pose(t):
        shake = 0.0
        for i, (e, at) in enumerate(notes):
            a = 0.03 + i * 0.1
            k = span(t, a, a + 0.17)
            slot = (-0.6, -0.05, 1.45)
            over = (slot[0], slot[1], slot[2] + 0.35)
            sink = ease(span(k, 0.72, 1.0))
            p = arc(at, over, ease(span(k, 0, 0.72)), 0.75)
            e.location = (p[0], p[1], p[2] - 0.95 * sink)
            grow = back(span(t, 0.9 + i * 0.025, 0.96 + i * 0.012))
            if t > 0.88:
                e.location, e.scale = at, (max(0.01, grow),) * 3
                show(e, grow > 0.02)
            else:
                e.scale = (1, 1, 1)
                show(e, sink < 0.97)
            shake += bump(t, a + 0.175, 0.04)
        m.scale = (1 + 0.025 * shake, 1 + 0.025 * shake, 1 - 0.05 * shake)
        busy = ease(span(t, 0.12, 0.2)) * (1 - ease(span(t, 0.48, 0.58)))
        for i, o in enumerate(bars):
            o.scale = (1, 1, 0.25 + 0.75 * busy * (0.55 + 0.45 * math.sin(math.tau * (t * 5 + i * 0.21))))
        out = ease(span(t, 0.4, 0.56))
        gone = ease(span(t, 0.7, 0.86))
        letter.location = (0.95 * out + 1.15 * gone, -0.1, 0.2)
        show(letter, 0.4 < t < 0.85)
        close = ease(span(t, 0.56, 0.64))
        flap.rotation_euler = (deg(150) * (1 - close), 0, 0)
        show(seal, close > 0.9 and 0.4 < t < 0.85)
        up = back(span(t, 0.8, 0.88)) - ease(span(t, 0.95, 1.0))
        flag.rotation_euler = (0, deg(-88) * (1 - up), 0)
        show(monday, 0.62 < t < 0.95)

    return pose
