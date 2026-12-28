"""3D office: each desk is a project and each little robot a coding agent. The one that waits for an answer raises its hand."""
import math

from scenes._small import deg, pointer, shoot, stand
from studio import CYAN, ORANGE, back, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.4
DESKS = ((-1.75, 0.55), (0.1, 0.55), (1.95, 0.55))
ASKS = 1                                         # the one in the middle
LINES = ((0.0, 0.62), (0.16, 0.44), (0.16, 0.56), (0.0, 0.34), (0.1, 0.5))


def robot(st, loc):
    e = st.empty(loc)
    st.cyl(0.05, 0.3, "steel", (0, 0, 0), r=0.01, n=24, base=True, parent=e)
    st.cyl(0.26, 0.06, "slate", (0, 0, 0), r=0.02, n=48, base=True, parent=e)
    st.cyl(0.27, 0.07, "slate", (0, 0, 0.3), r=0.025, n=48, base=True, parent=e)
    body = st.empty((0, 0, 0.36), parent=e)
    st.box((0.46, 0.34, 0.5), "bone", (0, 0, 0), r=0.12, seg=6, base=True, parent=body)
    head = st.empty((0, 0, 0.55), parent=body)
    st.box((0.5, 0.42, 0.38), "bone", (0, 0, 0), r=0.13, seg=6, base=True, parent=head)
    st.box((0.38, 0.05, 0.17), "graphite", (0, 0.2, 0.12), r=0.05, seg=4, base=True, parent=head)
    for x in (-0.09, 0.09):
        st.ball(0.035, st.glow(CYAN, 1.6), (x, 0.232, 0.205), sub=2, parent=head)
    st.cyl(0.018, 0.14, "steel", (0, 0, 0.36), r=0, n=16, base=True, parent=head)
    tip = [st.ball(0.055, st.glow(c, 1.6), (0, 0, 0.53), sub=3, parent=head) for c in (CYAN, ORANGE)]
    arms = []
    for x in (-0.28, 0.28):
        a = st.empty((x, 0, 0.4), parent=body)
        st.box((0.11, 0.42, 0.11), "stone", (0, 0.17, 0), r=0.05, seg=4, parent=a)
        st.ball(0.08, "slate", (0, 0.4, 0), sub=3, parent=a)
        arms.append(a)
    return e, body, head, arms, tip


def build(st):
    stand(st, 6.0, 3.3)
    st.box((5.5, 2.2, 0.03), "slab2", (0, 0.15, 0), r=0.01, base=True)
    crew = []
    for i, (x, y) in enumerate(DESKS):
        # the desk, the screen and what the project is about
        st.box((1.4, 0.72, 0.08), "chalk", (x, y, 0.66), r=0.03, base=True)
        for dx in (-0.6, 0.6):
            st.box((0.07, 0.6, 0.66), "slate", (x + dx, y, 0), r=0.02, base=True)
        st.box((0.34, 0.2, 0.04), "slate", (x, y + 0.16, 0.74), r=0.015, base=True)
        st.box((0.08, 0.06, 0.24), "slate", (x, y + 0.18, 0.74), r=0.015, base=True)
        scr = st.empty((x, y + 0.14, 0.92), (deg(-7), 0, 0))
        st.box((1.12, 0.07, 0.78), "slate", (0, 0, 0), r=0.045, base=True, parent=scr)
        st.box((1.02, 0.03, 0.68), "graphite", (0, -0.032, 0.05), r=0.03, base=True, parent=scr)
        rows = []
        for j, (off, long) in enumerate(LINES):
            pair = []
            for c in (CYAN, ORANGE):
                p = st.empty((-0.42 + off, -0.055, 0.62 - j * 0.115), parent=scr)
                st.box((long, 0.02, 0.055), st.glow(c, 1.1), (long / 2, 0, 0), r=0.012, seg=2, parent=p)
                pair.append(p)
            rows.append(pair)
        toy = (x + 0.5, y - 0.12, 0.74)
        if i == 0:
            st.box((0.2, 0.2, 0.2), "cyan_deep", toy, (0, 0, deg(20)), r=0.03, base=True)
        elif i == 1:
            st.cyl(0.13, 0.26, "cyan_deep", toy, r=0.02, r2=0.02, n=48, base=True)
        else:
            st.ball(0.125, "cyan_deep", (toy[0], toy[1], toy[2] + 0.125), sub=3)
        crew.append((robot(st, (x - 0.05, y - 0.78, 0.03)), rows))
    # what it says when it is stuck, and the person who answers
    bub = st.empty()
    colours = []
    for m in ("orange", "cyan"):
        g = st.empty(parent=bub)
        st.box((0.92, 0.16, 0.56), m, (0, 0, 0.18), r=0.14, seg=6, base=True, parent=g)
        st.extrude([(-0.16, 0.22), (0.12, 0.22), (-0.02, 0.0)], 0.13, m, (0, 0, 0), (math.pi / 2, 0, 0), r=0.01, parent=g)
        colours.append(g)
    dots = [st.ball(0.065, "chalk", (-0.24 + j * 0.24, -0.1, 0.46), sub=3, parent=bub) for j in range(3)]
    ok = st.tube([(-0.2, -0.1, 0.45), (-0.05, -0.1, 0.31), (0.24, -0.1, 0.62)], 0.042, "chalk", parent=bub, smooth=False)
    hand = pointer(st, 0.62)
    shoot(st, (0, 0, 1.0))

    def pose(t):
        stuck = ease(span(t, 0.1, 0.18))
        solved = ease(span(t, 0.62, 0.7))
        waits = stuck - solved
        for i, ((e, body, head, arms, tip), rows) in enumerate(crew):
            mine = waits if i == ASKS else 0.0
            asks = mine > 0.5
            e.rotation_euler = (0, 0, math.pi * mine)
            busy = 1 - mine
            body.location = (0, 0, 0.36 + 0.02 * busy * abs(math.sin(math.tau * (t * 3 + i * 0.3))) + 0.05 * mine)
            head.rotation_euler = (deg(5) * busy * math.sin(math.tau * (t * 2 + i * 0.37)), 0, deg(7) * busy * math.sin(math.tau * (t + i * 0.41)))
            for k, a in enumerate(arms):
                tap = 9 * math.sin(math.tau * (t * 6 + k * 0.5 + i * 0.2)) * busy
                up = 104 * mine + 12 * mine * math.sin(math.tau * t * 4) if k == 0 else -60 * mine
                a.rotation_euler = (deg(-8 + tap + up), deg(-34 * mine) if k == 0 else 0, 0)
            show(tip[0], not asks)
            show(tip[1], asks)
            for j, (cool, warm) in enumerate(rows):
                write = (t * 2 + i * 0.27 - j * 0.12) % 1.0                 # the code scrolls by, twice in the loop
                long = 1.0 if asks else min(1.0, 0.25 + 1.6 * write)
                cool.scale = (long, 1, 1)
                show(cool, not asks)
                show(warm, asks)
        up = back(span(t, 0.16, 0.24)) * (1 - ease(span(t, 0.84, 0.92)))
        x, y = DESKS[ASKS]
        press = span(t, 0.56, 0.6) - span(t, 0.6, 0.65)
        bub.location = (x + 0.02, y - 0.8, 1.62 + 0.02 * math.sin(math.tau * t * 3))
        k = max(0.01, up) * (1 - 0.1 * press)
        bub.scale = (k, k, k)
        good = t > 0.6
        for o in colours[0].children:
            show(o, up > 0.02 and not good)
        for o in colours[1].children:
            show(o, up > 0.02 and good)
        for j, o in enumerate(dots):
            show(o, up > 0.02 and not good)
            o.location = (-0.24 + j * 0.24, -0.1, 0.46 + 0.05 * max(0, math.sin(math.tau * (t * 5 - j * 0.16))))
        show(ok, up > 0.02 and good)
        # the pointer waits by the edge
        there = ease(span(t, 0.36, 0.54)) * (1 - ease(span(t, 0.7, 0.86)))
        hand.location = (2.35 + (x + 0.22 - 2.35) * there, -1.25 + (y - 1.02 + 1.25) * there, 0.75 + (2.06 - 0.75) * there + 0.35 * math.sin(math.pi * there))
        hand.scale = (1 - 0.12 * press,) * 3

    return pose
