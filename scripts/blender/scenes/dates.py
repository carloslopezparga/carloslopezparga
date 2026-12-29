"""Client timeline: every date a client is given hangs from the day the building work ends. Move that one and the rest follow."""
import math

from scenes._small import deg, pointer, shoot, stand
from studio import CYAN, ORANGE, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 72                  # one lap = the work ends later, and then sooner again
FPS = 14
STILL = 0.2
STEP = 0.25                  # a day on the ruler
AT = tuple(n * STEP for n in (0, 7, 11, 15))      # how far each date is from the first one: that is the rule
X0, SHIFT = -2.25, 3 * STEP


def plate(st, parent, icon):
    """A sign on its pole, with a strip of light: orange while its date is an old one."""
    st.cyl(0.05, 0.62, "steel", (0, 0, 0.1), r=0.008, n=28, base=True, parent=parent)
    st.box((0.84, 0.13, 0.92), "chalk", (0, 0, 0.68), r=0.07, seg=5, base=True, parent=parent)
    strip = [st.box((0.58, 0.05, 0.075), st.glow(c, 1.5), (0, -0.065, 0.76), r=0.02, seg=2, base=True, parent=parent) for c in (ORANGE, CYAN)]
    e = st.empty((0, -0.085, 1.24), parent=parent)
    if icon == "paper":
        st.box((0.36, 0.05, 0.46), "graphite", (0, 0, 0), r=0.03, seg=3, parent=e)
        for i, w in enumerate((0.22, 0.22, 0.13)):
            st.box((w, 0.02, 0.035), "chalk", (-(0.22 - w) / 2, -0.03, 0.11 - i * 0.11), r=0.006, seg=1, parent=e)
    elif icon == "power":
        bolt = [(0.05, 0.27), (-0.17, -0.04), (-0.02, -0.04), (-0.06, -0.27), (0.17, 0.06), (0.02, 0.06)]
        st.extrude(bolt, 0.05, "graphite", (0, 0, 0), (deg(90), 0, 0), r=0.008, parent=e)
    else:
        st.torus(0.12, (0.04, 0.025, 0.01), "graphite", (-0.13, 0, 0.09), (deg(90), 0, 0), n=48, square=True, parent=e)
        st.extrude([(-0.035, 0.035), (0.26, -0.26), (0.2, -0.32), (0.14, -0.26), (0.09, -0.31), (0.04, -0.26), (0.05, -0.17), (-0.085, -0.035)],
                   0.05, "graphite", (0, 0, 0.04), (deg(90), 0, 0), r=0.006, parent=e)
    return strip


def home(st, parent):
    """The home, on the same kind of cart as the rest."""
    wall = [(-0.42, 0), (0.42, 0), (0.42, 0.5), (0, 0.86), (-0.42, 0.5)]
    st.extrude(wall, 0.62, "bone", (0, 0.05, 0.12), (deg(90), 0, 0), r=0.015, parent=parent)
    roof = [(-0.56, 0.36), (0, 0.86), (0.56, 0.36), (0.56, 0.5), (0, 1.0), (-0.56, 0.5)]
    st.extrude(roof, 0.8, "orange", (0, 0.05, 0.14), (deg(90), 0, 0), r=0.015, parent=parent)
    st.box((0.2, 0.05, 0.36), "slate", (-0.12, -0.27, 0.12), r=0.015, seg=2, base=True, parent=parent)
    st.box((0.18, 0.05, 0.18), "graphite", (0.18, -0.27, 0.34), r=0.015, seg=2, base=True, parent=parent)
    # the crane that is still there
    st.tube([(-0.52, 0.42, 0.1), (-0.52, 0.42, 1.72)], 0.045, "steel", parent=parent, smooth=False)
    st.tube([(-0.78, 0.42, 1.66), (0.52, 0.42, 1.66)], 0.04, "steel", parent=parent, smooth=False)
    st.box((0.2, 0.16, 0.18), "slate", (-0.74, 0.42, 1.6), r=0.03, parent=parent)
    st.tube([(0.36, 0.42, 1.64), (0.36, 0.42, 1.36)], 0.012, "graphite", parent=parent, smooth=False)
    st.box((0.16, 0.12, 0.1), "brass", (0.36, 0.42, 1.32), r=0.02, parent=parent)


def build(st):
    stand(st, 5.7, 2.9)
    # a ruler of days
    st.box((5.3, 0.95, 0.2), "bone", (0, 0, 0), r=0.06, base=True)
    st.box((5.2, 0.16, 0.04), "slate", (0, 0.05, 0.19), r=0.012, base=True)
    for i in range(21):
        week = i % 5 == 0
        st.box((0.035, 0.24 if week else 0.13, 0.02), "slate" if week else "stone", (-2.5 + i * STEP, -0.47 + (0.12 if week else 0.065) + 0.02, 0.2), r=0.006, seg=1, base=True)
    carts, strips = [], []
    for i in range(len(AT)):
        e = st.empty()
        st.box((0.86 if i == 0 else 0.52, 0.66 if i == 0 else 0.4, 0.13), "slate", (0, 0.05, 0), r=0.04, base=True, parent=e)
        st.extrude([(-0.09, 0.0), (0.09, 0.0), (0, -0.16)], 0.03, "graphite", (0, -0.2 if i else -0.3, 0.015), r=0.005, parent=e)
        strips.append(plate(st, e, ("", "paper", "power", "key")[i]) if i else home(st, e))
        carts.append(e)
    # how far each one is from the one before: it never changes for long
    spans = []
    for i in range(1, len(AT)):
        n = 14
        spans.append(st.tube([(k / n, -0.62, 0.1 + 0.34 * math.sin(math.pi * k / n)) for k in range(n + 1)], 0.032, "cyan", smooth=False))
    hand = pointer(st, 0.62)
    shoot(st, (0, 0, 0.8), -12)

    def pose(t):
        def lap(a, b):                                          # there in the first half, back in the second
            return span(t, a, b) if t < 0.5 else 1 - span(t, a + 0.5, b + 0.5)

        first = ease(lap(0.1, 0.19))
        xs = [X0 + SHIFT * first]
        moving = t % 0.5
        for i in range(1, len(AT)):
            a = 0.15 + (len(AT) - 1 - i if t < 0.5 else i - 1) * 0.035     # whoever has room goes first
            k = lap(a, a + 0.1)
            f = back(k, 1.1) if t < 0.5 else 1 - back(1 - k, 1.1)
            xs.append(X0 + AT[i] + SHIFT * f)
            late = 0.115 < moving < a + 0.115
            show(strips[i][0], late)
            show(strips[i][1], not late)
            hop = bump(moving / 0.5, (a + 0.05) / 0.5, 0.11)
            carts[i].location = (xs[i], 0, 0.22 + 0.16 * hop)
        carts[0].location = (xs[0], 0, 0.22)
        for i, s in enumerate(spans):
            s.location, s.scale = (xs[i], 0, 0.1), (max(0.05, xs[i + 1] - xs[i]), 1, 1)
        press = max(bump(moving / 0.5, 0.145 / 0.5, 0.17), 0.0)
        near = ease(span(moving, 0.03, 0.09)) * (1 - ease(span(moving, 0.21, 0.3)))
        hand.location = (xs[0] + 0.1 + 0.28 * (1 - near), -0.78 - 0.32 * (1 - near) + 0.06 * press, 0.62 - 0.12 * (1 - near))
        hand.scale = (1 - 0.08 * press,) * 3

    return pose
