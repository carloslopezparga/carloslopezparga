"""Arbitrage detector: the money goes from one side to the other until it does not matter who wins. Then it lets you know."""
import math

from scenes._small import arc, deg, shoot, stand
from studio import CYAN, ORANGE, TAU, back, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.62
ARM = 1.62
LEFT, RIGHT = 5, 1                     # how the money starts, on each side
MOVES = (0.12, 0.3)                    # when a piece jumps to the other side
TILT = 3.4                             # degrees for each piece of difference


def build(st):
    stand(st, 5.8, 3.3)
    # where it reads: three boards with the prices of the moment, which never stay still
    odds = []
    for i, x in enumerate((-1.75, 0.0, 1.75)):
        e = st.empty((x, 1.15, 0), (deg(-8), 0, 0))
        st.box((0.5, 0.3, 0.1), "slate", (x, 1.18, 0), r=0.03, base=True)
        st.box((0.1, 0.08, 0.5), "slate", (0, 0.04, 0), r=0.02, base=True, parent=e)
        st.box((1.35, 0.1, 0.92), "chalk", (0, 0, 0.45), r=0.05, seg=4, base=True, parent=e)
        st.box((1.2, 0.04, 0.78), "graphite", (0, -0.045, 0.52), r=0.035, base=True, parent=e)
        for j in range(5):
            p = st.empty((-0.44 + j * 0.22, -0.075, 0.58), parent=e)
            st.box((0.14, 0.03, 0.62), "chalk" if j % 2 else "stone", (0, 0, 0.31), r=0.015, seg=2, parent=p)
            odds.append((p, i, j))
    # the scales
    st.cyl(0.62, 0.12, "bone", (0, -0.25, 0), r=0.04, n=96, base=True)
    st.cyl(0.4, 0.1, "bone", (0, -0.25, 0.11), r=0.04, n=96, base=True)
    st.cyl(0.085, 1.9, "steel", (0, -0.25, 0.2), r=0.01, n=48, base=True)
    st.cyl(0.17, 0.3, "bone", (0, -0.25, 2.1), (math.pi / 2, 0, 0), r=0.03, n=64)
    lamp = [st.ball(0.13, m, (0, -0.25, 2.42), sub=3) for m in (st.glow(ORANGE, 1.4), st.glow(CYAN, 2.2))]
    st.cyl(0.08, 0.1, "slate", (0, -0.25, 2.25), r=0.01, n=32, base=True)
    beam = st.empty((0, -0.25, 2.1))
    st.box((ARM * 2 + 0.2, 0.12, 0.13), "bone", (0, 0, 0), r=0.05, seg=5, parent=beam)
    st.box((0.05, 0.05, 0.5), "slate", (0, -0.18, -0.26), r=0.01, parent=beam)
    pans = []
    for side in (-1, 1):
        p = st.empty()
        for a in range(3):
            u, v = 0.52 * math.cos(TAU * a / 3 + 0.5), 0.52 * math.sin(TAU * a / 3 + 0.5)
            st.tube([(0, 0, 0), (u, v, -1.1)], 0.012, "steel", parent=p, smooth=False)
        st.cyl(0.5, 0.09, "steel", (0, 0, -1.14), r=0.03, r2=0.62, n=96, parent=p)
        st.cyl(0.52, 0.02, "slate", (0, 0, -1.095), r=0, n=96, parent=p)
        st.ball(0.05, "slate", (0, 0, 0), sub=2, parent=p)
        pans.append(p)
    total = LEFT + RIGHT
    coins = [[st.cyl(0.25, 0.11, m, r=0.025, n=64) for m in ("orange", "cyan")] for _ in range(total)]
    # the note that leaves when both sides weigh the same
    plane = st.empty()
    st.extrude([(0, 0.62), (-0.42, -0.4), (0, -0.2)], 0.025, "cyan", (0, 0, 0), (0, deg(-14), 0), r=0.004, parent=plane)
    st.extrude([(0, 0.62), (0, -0.2), (0.42, -0.4)], 0.025, "cyan", (0, 0, 0), (0, deg(14), 0), r=0.004, parent=plane)
    st.extrude([(0, 0.6), (-0.03, -0.32), (0.03, -0.32)], 0.2, "cyan_deep", (0, 0, -0.09), r=0.004, parent=plane)
    shoot(st, (0, 0, 1.2), azimuth=0)                # from the front, so that level looks level

    def seat(side, n):
        """Place `n` of a pan: three coins to a floor."""
        a = TAU * (n % 3) / 3 + 0.5 + side
        return (0.24 * math.cos(a), 0.24 * math.sin(a), -1.03 + 0.115 * (n // 3))

    def pose(t):
        # the beam follows the difference, and swings a little each time it changes
        diff = LEFT - RIGHT
        angle = diff * TILT
        for m in MOVES:
            u = span(t, m + 0.1, m + 0.26)
            angle -= 2 * TILT * (1 - (1 - u) * math.exp(-4 * u) * math.cos(TAU * 1.2 * u))
        home = ease(span(t, 0.88, 0.99))
        angle += (diff * TILT - angle) * home
        beam.rotation_euler = (0, -deg(angle), 0)
        ends = []
        for side, p in zip((-1, 1), pans):
            a = -deg(angle)
            p.location = (side * ARM * math.cos(a), -0.25, 2.1 - side * ARM * math.sin(a))
            ends.append(p.location.copy())
        level = 0.54 < t < 0.88
        show(lamp[0], not level)
        show(lamp[1], level)
        for n, pair in enumerate(coins):
            side = 0 if n < LEFT else 1
            at = seat(-1 if side == 0 else 1, n if side == 0 else n - LEFT)
            spot = tuple(u + v for u, v in zip(ends[side], at))
            if n in (LEFT - 1, LEFT - 2):                       # these two change sides, and go back at the end
                m = MOVES[LEFT - 1 - n]
                k = ease(span(t, m, m + 0.14))
                there = seat(1, RIGHT + LEFT - 1 - n)
                goal = tuple(u + v for u, v in zip(ends[1], there))
                spot = arc(spot, goal, k, 0.55)
                if t > 0.86:
                    spot = arc(goal, tuple(u + v for u, v in zip(ends[0], at)), ease(span(t, 0.86, 0.98)), 0.7)
            for o in pair:
                o.location = spot
            show(pair[0], not level)
            show(pair[1], level)
        for p, i, j in odds:
            p.scale = (1, 1, 0.45 + 0.4 * math.sin(TAU * (t * (1 + (i + j) % 2) + i * 0.31 + j * 0.23)))
        k = span(t, 0.56, 0.86)
        f = ease(min(1, k * 1.02)) if k < 1 else 1
        plane.location = (0.1 + 2.3 * f, -0.5 - 0.5 * math.sin(math.pi * f), 2.5 + 0.55 * f + 0.25 * math.sin(math.pi * f))
        plane.rotation_euler = (deg(38), deg(18 * math.sin(math.pi * f)), deg(-66))
        size = back(span(k, 0.0, 0.2)) * (1 - ease(span(k, 0.82, 1.0)))
        plane.scale = (max(0.01, size),) * 3
        show(plane, size > 0.02 and 0 < k < 1)

    return pose
