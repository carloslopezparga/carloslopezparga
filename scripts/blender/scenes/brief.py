"""Leadership brief: a long sheet, the few lines that matter, and one page where every figure is checked."""
import math

from scenes._small import arc, deg, shoot, stand, tick
from studio import CYAN, ORANGE, back, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 64
FPS = 14
STILL = 0.7
ROWS = 11
PICK = (2, 5, 8)


def build(st):
    stand(st, 5.4, 3.3)
    # the long sheet
    A = (-1.5, 0.25, 0.1)
    long = st.empty(A, (deg(-9), 0, deg(12)))
    st.box((1.7, 0.12, 3.25), "chalk", (0, 0, 0), r=0.05, seg=5, base=True, parent=long)
    st.box((1.5, 0.04, 0.2), "slate", (0, -0.055, 2.92), r=0.03, base=True, parent=long)
    st.box((1.15, 0.6, 0.12), "slate", (A[0], A[1] + 0.05, 0), (0, 0, deg(12)), r=0.04, base=True)
    def row(i):
        return 2.72 - i * 0.24
    for i in range(ROWS):
        for x, w in ((-0.5, 0.42), (0.02, 0.5), (0.53, 0.34)):
            if i in PICK:
                st.box((w, 0.02, 0.1), "slab2", (x, -0.055, row(i)), r=0.01, seg=1, parent=long)
            else:
                st.box((w, 0.03, 0.1), "stone", (x, -0.06, row(i)), r=0.012, seg=2, parent=long)
    # the page that is read
    B = (1.25, -0.15, 0.1)
    page = st.empty(B, (deg(-9), 0, deg(-10)))
    st.box((2.1, 0.14, 2.25), "bone", (0, 0, 0), r=0.06, seg=5, base=True, parent=page)
    st.box((1.5, 0.65, 0.12), "slate", (B[0], B[1] + 0.05, 0), (0, 0, deg(-10)), r=0.04, base=True)
    st.box((1.86, 0.05, 1.98), "graphite", (0, -0.06, 0.13), r=0.04, base=True, parent=page)
    st.box((0.8, 0.03, 0.12), "chalk", (-0.4, -0.09, 1.78), r=0.015, seg=2, parent=page)
    # the three lines: they leave the sheet in orange and settle on the page in cyan
    def at(e_loc, turn, x, z, out):
        c, s = math.cos(deg(turn)), math.sin(deg(turn))
        y = -out * math.cos(deg(9)) + z * math.sin(deg(9))
        h = z * math.cos(deg(9)) + out * math.sin(deg(9))
        return (e_loc[0] + x * c - y * s, e_loc[1] + x * s + y * c, e_loc[2] + h)
    flying = []
    for n, i in enumerate(PICK):
        e = st.empty()
        faces = (st.box((1.42, 0.05, 0.15), "orange", (0, -0.013, 0), r=0.02, seg=3, parent=e),
                 st.box((1.42, 0.05, 0.15), "cyan", (0, 0.037, 0), r=0.02, seg=3, parent=e))
        flying.append((e, faces, at(A, 12, 0, row(i), 0.1), at(B, -10, -0.06, 1.38 - n * 0.44, 0.13)))
    # the glass that checks each figure
    glass = st.empty()
    st.torus(0.34, 0.055, "steel", (0, 0, 0), (deg(90), 0, 0), parent=glass)
    st.cyl(0.33, 0.02, st.acrylic("#DFF7FA", 0.22, key="lens"), (0, 0, 0), (deg(90), 0, 0), r=0.005, parent=glass)
    st.tube([(0.26, 0, -0.26), (0.66, 0, -0.66)], 0.07, "slate", parent=glass, smooth=False)
    marks = [tick(st, 0.2, page, (0.8, -0.12, 1.38 - n * 0.44), "chalk", 0.026) for n in range(len(PICK))]
    shoot(st, (0, 0, 1.3), -8)

    def pose(t):
        clear = ease(span(t, 0.9, 0.97))
        for n, (e, (warm, cool), p, q) in enumerate(flying):
            a = 0.05 + n * 0.1
            k = ease(span(t, a + 0.03, a + 0.24))
            pop = back(span(t, a - 0.04, a + 0.02))
            out = arc(p, q, k, 0.28)
            e.location = (out[0], out[1] - 0.75 * 4 * k * (1 - k) * 0.6, out[2])
            e.rotation_euler = (deg(-9), 0, deg(12 - 22 * k) + math.pi * ease(span(k, 0.45, 1.0)))
            e.scale = (max(0.01, pop * (1 - clear)), 1, max(0.01, 1 - clear))
            show(e, pop > 0.02 and clear < 0.98)
            if pop > 0.02 and clear < 0.98:
                show(cool, k > 0.03)                # flat against the paper, only the side that is seen
                show(warm, k < 0.97)
        go = [span(t, 0.46 + n * 0.12, 0.54 + n * 0.12) for n in range(3)]
        rest = (1.95, -1.2, 0.5)
        spots = [rest] + [at(B, -10, 0.3, 1.38 - n * 0.44, 0.42) for n in range(3)]
        here = rest
        for n in range(3):
            here = tuple(a + (b - a) * ease(go[n]) for a, b in zip(here, spots[n + 1]))
        home = ease(span(t, 0.82, 0.93))
        glass.location = tuple(a + (b - a) * home for a, b in zip(here, rest))
        glass.rotation_euler = (deg(-9), 0, deg(-10))
        for n, m in enumerate(marks):
            k = back(span(t, 0.545 + n * 0.12, 0.6 + n * 0.12)) * (1 - clear)
            m.scale = (max(0.01, k),) * 3
            show(m, k > 0.03)

    return pose
