"""CS50 AI: a camera looks at the traffic signs that go by, a small network thinks, and the right shape lights up."""
import math

from scenes._small import deg, shoot, stand
from studio import CYAN, ORANGE, TAU, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.3
LAYERS = (3, 4, 3)


def outline(kind, r):
    n, turn = {"stop": (8, math.pi / 8), "round": (48, 0), "warn": (3, math.pi / 2)}[kind]
    k = {"stop": 1.04, "round": 0.96, "warn": 1.22}[kind]
    low = {"warn": -0.12 * r}.get(kind, 0)
    return [(r * k * math.cos(turn + TAU * i / n), low + r * k * math.sin(turn + TAU * i / n)) for i in range(n)]


KINDS = ("warn", "round", "stop")


def sign(st, kind, r, parent=None, loc=(0, 0, 0), material="orange", inside="chalk", thick=0.09):
    e = st.empty(loc, (math.pi / 2, 0, 0), parent=parent)
    st.extrude(outline(kind, r), thick, material, (0, 0, 0), r=0.015, parent=e)
    if inside:
        st.extrude(outline(kind, r * 0.72), thick, inside, (0, 0, 0.018), r=0.01, parent=e)
    return e


def build(st):
    stand(st, 5.8, 3.3)
    # the road: a belt that brings a sign, then another
    st.box((5.5, 0.85, 0.18), "slate", (0, -0.75, 0), r=0.06, base=True)
    st.box((5.42, 0.66, 0.05), "rubber", (0, -0.75, 0.16), r=0.02, base=True)
    dashes = [st.box((0.34, 0.07, 0.02), "stone", (0, -0.75, 0.205), r=0.008, seg=1) for _ in range(9)]
    gap = 1.8
    signs = []
    for i in range(6):
        e = st.empty()
        st.cyl(0.16, 0.05, "graphite", (0, 0, 0), r=0.015, n=40, base=True, parent=e)
        st.cyl(0.035, 0.42, "steel", (0, 0.03, 0), r=0.005, n=20, base=True, parent=e)
        sign(st, KINDS[i % 3], 0.32, e, (0, -0.02, 0.6))
        signs.append(e)
    # the camera that looks at them, from the left
    c = st.empty((-1.95, 0.55, 0))
    for a in (90, 210, 330):
        x, y = 0.34 * math.cos(deg(a)), 0.34 * math.sin(deg(a))
        st.tube([(x, y, 0), (0, 0, 1.12)], 0.035, "slate", parent=c, smooth=False)
    body = st.empty((0, 0, 1.3), (0, 0, deg(-38)), parent=c)
    st.box((0.56, 0.7, 0.46), "bone", (0, 0.06, 0), r=0.09, seg=5, parent=body)
    st.cyl(0.19, 0.24, "graphite", (0, -0.38, 0), (math.pi / 2, 0, 0), r=0.03, n=64, parent=body)
    st.cyl(0.135, 0.03, "carbon", (0, -0.5, 0), (math.pi / 2, 0, 0), r=0.01, n=64, parent=body)
    eye = st.torus(0.165, 0.022, st.glow(CYAN, 1.5, key="eye"), (0, -0.505, 0), (math.pi / 2, 0, 0), n=64, parent=body)
    eye_glow = eye.material_slots[0].material
    st.box((0.2, 0.26, 0.1), "slate", (0, 0.1, 0.27), r=0.03, parent=body)
    # the network
    net = st.empty((0.05, 0.75, 0))
    st.box((2.1, 0.62, 0.5), "bone", (0, 0, 0), r=0.07, base=True, parent=net)
    st.box((2.16, 0.68, 0.1), "slate", (0, 0, 0), r=0.03, base=True, parent=net)
    st.box((1.94, 0.46, 0.03), "graphite", (0, 0, 0.49), r=0.01, base=True, parent=net)
    at, beads = [], []
    for li, n in enumerate(LAYERS):
        x = (li - 1) * 0.78
        at.append([(x, 0, 1.52 + (j - (n - 1) / 2) * 0.46) for j in range(n)])
        st.cyl(0.028, at[-1][-1][2] - 0.5, "steel", (x, 0, 0.5), r=0.005, n=16, base=True, parent=net)
        for j, p in enumerate(at[-1]):
            m = st.glow(CYAN, 0.2, key=f"b{li}{j}")
            st.ball(0.13, m, p, sub=3, parent=net)
            st.torus(0.165, 0.025, "bone", p, (math.pi / 2, 0, 0), n=48, m=12, parent=net)
            beads.append((m, li, j))
    for li in range(2):
        for a in at[li]:
            for b in at[li + 1]:
                st.tube([a, b], 0.011, "steel", parent=net, smooth=False)
    # what it can answer
    b = st.empty((2.1, 0.62, 0), (0, 0, deg(-8)))
    st.box((0.86, 0.34, 0.14), "slate", (0, 0.05, 0), r=0.04, base=True, parent=b)
    for x in (-0.24, 0.24):
        st.box((0.1, 0.1, 0.5), "slate", (x, 0.05, 0.1), r=0.02, base=True, parent=b)
    st.box((0.8, 0.14, 2.1), "chalk", (0, 0.05, 0.42), r=0.06, seg=4, base=True, parent=b)
    answers = []
    for i, kind in enumerate(KINDS):
        z = 2.13 - i * 0.66
        st.box((0.62, 0.04, 0.56), "graphite", (0, -0.03, z), r=0.05, seg=4, parent=b)
        off = sign(st, kind, 0.19, b, (0, -0.055, z), "slate", None, 0.03)
        on = sign(st, kind, 0.2, b, (0, -0.07, z), st.glow(CYAN, 1.5), None, 0.04)
        answers.append((off, on))
    shoot(st, (0, 0, 1.05))

    def pose(t):
        step = t * 3
        turn = math.floor(step + 1e-6) % 3
        u = step - math.floor(step + 1e-6)
        slide = (math.floor(step + 1e-6) + ease(span(u, 0.0, 0.34)))
        for i, e in enumerate(signs):
            x = ((i - slide + 2.5) % 6 - 2.5) * gap - 0.45
            e.location = (x, -0.75, 0.21)
            edge = min(1, max(0.01, (2.62 - abs(x)) / 0.3))                  # they come and go at the ends of the belt
            e.scale = (edge,) * 3
            for o in e.children_recursive:
                show(o, edge > 0.02)
        for i, o in enumerate(dashes):
            x = ((i * 0.6 - slide * gap + 2.7) % 5.4) - 2.7
            o.location = (x, -0.75, 0.205)
            show(o, abs(x) < 2.5)
        st.set_glow(eye_glow, 0.35 + 2.4 * bump(u, 0.42, 0.12))
        now = (turn + 1) % 3
        for m, li, j in beads:
            chosen = li < 2 and (j * 2 + li + now) % 3 != 0 or li == 2 and 2 - j == now
            st.set_glow(m, 0.12 + (2.3 if chosen else 0.35) * max(bump(u, 0.52 + li * 0.1, 0.1), 0.9 * (span(u, 0.7, 0.74) - span(u, 0.95, 1.0)) if li == 2 else 0))
        for i, (off, on) in enumerate(answers):
            lit = i == now and 0.72 < u < 0.99
            for o in on.children:
                show(o, lit)

    return pose
