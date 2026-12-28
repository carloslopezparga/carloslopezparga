"""Launch readiness: what each home still needs before it goes on sale. The arms let go one by one, and then it is ready."""
import math

from scenes._small import deg, shoot, stand, tick
from scenes.record import house
from studio import CYAN, ORANGE, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.72
ARMS = 4


def build(st):
    stand(st, 5.6, 3.7)
    # the pad
    st.cyl(1.42, 0.16, "slab2", (0.45, 0.1, 0), r=0.05, n=128, base=True)
    ring = st.torus(1.2, (0.035, 0.03, 0.012), st.glow(CYAN, 1.5), (0.45, 0.1, 0.165), square=True)
    st.torus(1.2, (0.05, 0.02, 0.01), "slate", (0.45, 0.1, 0.155), square=True)
    home, _ = house(st, (0.45, 0.15, 0.16), 1.0)
    # the tower, with a lamp and an arm for each thing that is still missing
    x = -1.62
    st.box((0.62, 0.62, 2.9), "bone", (x, 0.15, 0), r=0.07, seg=4, base=True)
    st.box((0.72, 0.72, 0.14), "slate", (x, 0.15, 0), r=0.04, base=True)
    st.box((0.72, 0.72, 0.14), "slate", (x, 0.15, 2.84), r=0.04, base=True)
    st.box((0.36, 0.05, 2.42), "graphite", (x, -0.17, 0.28), r=0.04, base=True)
    lamps, arms = [], []
    for i in range(ARMS):
        z = 0.56 + i * 0.6
        lamps.append([st.ball(0.125, st.glow(c, 1.8), (x, -0.22, z), sub=3) for c in (ORANGE, CYAN)])
        arm = st.empty((x + 0.3, 0.15, min(z, 1.95)))
        st.box((0.95, 0.12, 0.1), "steel", (0.47, 0, 0), r=0.03, parent=arm)
        st.box((0.12, 0.34, 0.26), "orange", (0.95, 0, 0), r=0.04, parent=arm)
        arms.append(arm)
    # the board that goes up when it can be sold
    sign = st.empty((2.05, -1.05, 0))
    st.box((0.1, 0.1, 1.5), "slate", (0, 0, 0), r=0.025, base=True, parent=sign)
    st.box((1.0, 0.1, 0.72), "chalk", (0, -0.06, 0.82), r=0.05, seg=4, base=True, parent=sign)
    st.box((0.84, 0.05, 0.56), "cyan", (0, -0.11, 0.9), r=0.035, seg=3, base=True, parent=sign)
    tick(st, 0.42, sign, (0, -0.16, 1.18))
    shoot(st, (0.1, 0, 1.0))

    def pose(t):
        back_on = ease(span(t, 0.88, 0.97))
        for i, (arm, (warm, cool)) in enumerate(zip(arms, lamps)):
            a = 0.07 + i * 0.125
            free = ease(span(t, a, a + 0.1)) - back_on
            arm.rotation_euler = (0, 0, deg(74) * free)
            done = free > 0.5
            show(warm, not done)
            show(cool, done)
        ready = span(t, 0.6, 0.7)
        hop = bump(t, 0.68, 0.09)
        home.location = (0.45, 0.15, 0.16 + 0.42 * hop)
        squash = bump(t, 0.6, 0.035) + bump(t, 0.775, 0.035)
        home.scale = (1 + 0.05 * squash, 1 + 0.05 * squash, 1 - 0.09 * squash)
        show(ring, 0.6 < t < 0.9)
        up = back(ready) * (1 - ease(span(t, 0.86, 0.94)))
        sign.location = (2.05, -1.05, 0)
        sign.scale = (max(0.01, up),) * 3
        show(sign, up > 0.02)

    return pose
