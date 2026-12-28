"""Revenue dashboard: two sheets matched one line at a time. The one that does not agree raises a flag, and lowers it when it does."""
import math

from scenes._small import deg, shoot, stand
from studio import CYAN, ORANGE, back, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 64
FPS = 14
STILL = 0.52
LONG = (1.02, 0.66, 0.9, 0.78, 0.5)
ODD, SHORT = 3, 0.42


def build(st):
    stand(st, 5.2, 2.7)
    W, H = 1.85, 2.5
    rows, links = [], []
    boards = []
    for side, x in ((-1, -1.38), (1, 1.38)):
        e = st.empty((x, 0.35, 0.1), (deg(-10), 0, deg(9 * -side)))
        st.box((W, 0.14, H), "chalk" if side < 0 else "bone", (0, 0, 0), r=0.06, seg=5, base=True, parent=e)
        st.box((W - 0.2, 0.05, 0.26), "slate", (0, -0.065, H - 0.4), r=0.03, base=True, parent=e)
        st.box((1.2, 0.62, 0.12), "slate", (x, 0.42, 0), (0, 0, deg(9 * -side)), r=0.04, base=True)
        boards.append(e)
        for i, long in enumerate(LONG):
            z = H - 0.72 - i * 0.375
            st.box((W - 0.3, 0.03, 0.27), "graphite", (0, -0.075, z), r=0.02, seg=2, parent=e)
            pivot = st.empty((-0.66, -0.1, z), parent=e)
            for name, m in (("wait", "stone"), ("good", st.glow(CYAN, 0.8)), ("bad", st.glow(ORANGE, 1.4))):
                bar = st.empty(parent=pivot)
                st.box((1.0, 0.05, 0.15), m, (0.5, 0, 0), r=0.02, seg=2, parent=bar)
                rows.append((side, i, name, bar))
    # a bridge between each pair that agrees, from edge to edge of the boards
    for i in range(len(LONG)):
        u = H - 0.72 - i * 0.375
        y, z = 0.2 + u * math.sin(deg(10)), 0.1 + u * math.cos(deg(10))
        links.append(st.tube([(-0.5, y, z), (-0.24, y - 0.4, z), (0.24, y - 0.4, z), (0.5, y, z)], 0.04, "cyan"))
    flag = st.empty((1.98, 0.75, 2.45))
    st.box((0.07, 0.07, 0.95), "steel", (0, 0, 0), r=0.02, base=True, parent=flag)
    st.extrude([(0, 0), (0.62, 0.2), (0, 0.4)], 0.07, "orange", (0.03, 0, 0.5), (3.14159 / 2, 0, 0), r=0.015, parent=flag)
    # the light that goes down the lines
    eye = st.box((4.5, 0.05, 0.05), st.glow(CYAN, 2.0), r=0.02)
    shoot(st, (0, 0, 1.15), -12)

    def pose(t):
        clear = ease(span(t, 0.9, 0.97))
        fixed = ease(span(t, 0.62, 0.7))
        for side, i, name, bar in rows:
            seen = t > 0.05 + i * 0.085 and t < 0.93
            odd = i == ODD
            state = "wait" if not seen else ("bad" if odd and fixed < 0.5 else "good")
            show(bar, name == state)
            long = LONG[i]
            if odd and side > 0:
                long = SHORT + (LONG[i] - SHORT) * (fixed - clear)
            bar.scale = (long, 1, 1)
        for i, link in enumerate(links):
            a = 0.05 + i * 0.085 if i != ODD else 0.7
            k = back(span(t, a, a + 0.06)) * (1 - clear)
            link.scale = (max(0.01, k), 1, 1)
            show(link, k > 0.03)
        up = back(span(t, 0.33, 0.42)) * (1 - ease(span(t, 0.72, 0.79)))
        flag.scale = (1, 1, max(0.01, up))
        flag.location = (1.98, 0.75, 2.45)
        show(flag, up > 0.03)
        k = span(t, 0.02, 0.45)
        eye.location = (0, -0.42, 0.1 + 2.5 - 0.55 - k * 1.8)
        show(eye, 0 < k < 1)

    return pose
