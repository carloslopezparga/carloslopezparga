"""Renovation queue: who is waiting for building work to start, for how long, and which papers each one still lacks."""
import math

from scenes._small import deg, leaf, shoot, stand
from scenes.record import house
from studio import CYAN, ORANGE, TAU, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 66                  # one lap = one project through the gate
FPS = 14
STILL = 0.27
PAPERS = 3
PITCH = 1.42
FRONT = 0.45                 # where the first of the queue stands
Y = -0.62
GATE = 1.3


def project(st):
    """A tray with room for its papers, and a lamp for each: orange while it is missing."""
    e = st.empty()
    st.box((1.12, 0.92, 0.12), "slate", (0, 0, 0), r=0.04, base=True, parent=e)
    st.box((1.02, 0.1, 0.42), "bone", (0, -0.38, 0.08), r=0.035, base=True, parent=e)
    st.box((1.02, 0.08, 0.62), "bone", (0, 0.38, 0.08), r=0.035, base=True, parent=e)
    for x in (-0.48, 0.48):
        st.box((0.07, 0.8, 0.36), "bone", (x, 0, 0.08), r=0.025, base=True, parent=e)
    papers, lamps = [], []
    for i in range(PAPERS):                                     # from the back to the front, each a step lower
        papers.append(leaf(st, 0.76, 0.86, 2, "cyan", "chalk", e, (0.03 - i * 0.03, 0.24 - i * 0.22, 0.98 - i * 0.2), thick=0.06))
        lamps.append([st.cyl(0.085, 0.05, st.glow(c, 1.6), (-0.28 + i * 0.28, -0.44, 0.3), (deg(90), 0, 0), r=0.015, n=32, parent=e)
                      for c in (ORANGE, CYAN)])
    return e, papers, lamps


def build(st):
    stand(st, 6.3, 3.5)
    # the lane, with its places marked
    st.box((4.7, 1.2, 0.1), "slate", (-0.6, Y, 0), r=0.04, base=True)
    st.box((4.6, 1.06, 0.05), "rubber", (-0.6, Y, 0.08), r=0.02, base=True)
    # the clock of the wait
    c = (-1.85, 1.05)
    st.cyl(0.07, 1.5, "steel", (*c, 0), r=0.01, n=32, base=True)
    st.box((0.7, 0.5, 0.1), "slate", (*c, 0), r=0.04, base=True)
    clock = st.empty((c[0], c[1] - 0.06, 2.0), (deg(-6), 0, deg(-8)))
    st.cyl(0.8, 0.16, "slate", (0, 0, 0), (deg(90), 0, 0), r=0.04, n=96, parent=clock)
    st.cyl(0.7, 0.05, "chalk", (0, -0.08, 0), (deg(90), 0, 0), r=0.015, n=96, parent=clock)
    for i in range(12):
        a = TAU * i / 12
        st.box((0.05, 0.03, 0.15 if i % 3 == 0 else 0.09), "stone", (0.56 * math.sin(a), -0.11, 0.56 * math.cos(a)), (0, a, 0), r=0.008, seg=1, parent=clock)
    hands = []
    for long, wide, m in ((0.32, 0.075, "graphite"), (0.5, 0.05, "graphite")):
        h = st.empty((0, -0.135, 0), parent=clock)
        st.box((wide, 0.035, long + 0.08), m, (0, 0, -0.08), r=0.015, seg=2, base=True, parent=h)
        hands.append(h)
    st.cyl(0.06, 0.06, "orange", (0, -0.15, 0), (deg(90), 0, 0), r=0.015, n=32, parent=clock)
    # the gate
    st.box((0.2, 0.26, 0.92), "bone", (GATE, Y - 0.66, 0), r=0.05, base=True)
    st.box((0.26, 0.32, 0.12), "slate", (GATE, Y - 0.66, 0), r=0.03, base=True)
    arm = st.empty((GATE, Y - 0.66, 0.78))
    for i in range(5):
        st.box((0.1, 0.262, 0.12), "orange" if i % 2 == 0 else "chalk", (0, 0.1 + i * 0.26, 0), r=0.025, seg=2, parent=arm)
    # the building work: a home behind its scaffold
    site = st.empty((2.16, 0.72, 0), (0, 0, deg(-4)))
    home, _ = house(st, (0, 0, 0), 0.8)
    home.parent = site
    w, d = 0.8, 0.74
    for x in (-w, 0, w):
        st.cyl(0.035, 2.3, "steel", (x, -d, 0), r=0.008, n=20, base=True, parent=site)
    for z in (0.82, 1.62):
        st.box((2 * w + 0.16, 0.34, 0.06), "stone", (0, -d + 0.08, z), r=0.015, seg=2, base=True, parent=site)
        st.tube([(-w, -d, z + 0.42), (w, -d, z + 0.42)], 0.022, "steel", parent=site, smooth=False)
    st.tube([(-w, -d - 0.03, 0.06), (0, -d - 0.03, 0.82)], 0.02, "steel", parent=site, smooth=False)
    st.tube([(0, -d - 0.03, 0.88), (w, -d - 0.03, 1.62)], 0.02, "steel", parent=site, smooth=False)
    lit = st.ball(0.12, st.glow(CYAN, 1.8), (w, -d, 2.4), sub=3, parent=site)
    st.ball(0.1, "slate", (w, -d, 2.4), sub=3, parent=site)

    queue = [project(st) for _ in range(4)]
    flying = [leaf(st, 0.76, 0.86, 2, "orange", "chalk", thick=0.06) for _ in range(3)]
    shoot(st, (0, 0, 0.95), -15)

    def pose(t):
        hands[0].rotation_euler = (0, TAU * (t / 12 + 1 / 3), 0)
        hands[1].rotation_euler = (0, TAU * t, 0)
        go = ease(span(t, 0.46, 0.68))                          # the first goes through
        for n, (e, papers, lamps) in enumerate(queue):
            had = 2 - n if n < 3 else 0                         # the papers it had when the lap began
            lands = 0.2 + n * 0.09
            has = had + (1 if n < 3 and t >= lands else 0)
            k = 1.0
            if n == 0:
                x = FRONT + 1.75 * go
                k = 1 - ease(span(t, 0.62, 0.7))
            elif n < 3:
                x = FRONT - PITCH * n + PITCH * ease(span(t, 0.6 + n * 0.05, 0.76 + n * 0.05))   # and the rest move up
            else:
                x, k = FRONT - PITCH * 2, back(span(t, 0.88, 0.97), 0.9)
            thud = bump(t, lands + 0.01, 0.035) if n < 3 else 0
            e.location = (x, Y, 0.12)
            e.scale = (max(0.01, k) * (1 + 0.03 * thud), max(0.01, k) * (1 + 0.03 * thud), max(0.01, k) * (1 - 0.07 * thud))
            show(e, k > 0.02)
            for i in range(PAPERS if k > 0.02 else 0):
                show(papers[i], i < has)
                show(lamps[i][0], i >= has)
                show(lamps[i][1], i < has)
        for n, f in enumerate(flying):
            a = 0.03 + n * 0.09
            k = span(t, a, a + 0.17)
            i = 2 - n
            rest = (FRONT - PITCH * n + 0.03 - i * 0.03, Y + 0.24 - i * 0.22, 0.12 + 0.98 - i * 0.2)
            pop = back(span(t, a - 0.025, a + 0.03))
            fall = ease(span(k, 0.25, 1.0))
            f.location = (rest[0] + 0.28 * (1 - fall), rest[1] - 0.1 * (1 - fall), rest[2] + 1.35 * (1 - fall))
            f.rotation_euler = (0, deg(-16) * (1 - fall), deg(20) * (1 - fall))
            f.scale = (max(0.01, pop),) * 3
            show(f, pop > 0.02 and k < 1)
        up = back(span(t, 0.38, 0.47), 0.8) - ease(span(t, 0.7, 0.79))
        arm.rotation_euler = (deg(78) * up, 0, 0)
        show(lit, 0.62 < t < 0.92)

    return pose
