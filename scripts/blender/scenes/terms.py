"""Revenue by contract: the terms, written once as rules, and every sale goes under all of them."""
from scenes._small import arc, deg, leaf, shoot, stand
from studio import CYAN, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60                  # one lap = one sale to the next
FPS = 14
STILL = 0.2
PITCH = 2.0                  # distance between sales
GATES = (-0.95, 0.35, 1.65)
Y = -0.35
START = -2.35


def sale(st):
    """A small home on a tray, with room for its coins."""
    e = st.empty()
    st.box((1.0, 0.72, 0.08), "slate", (0, 0, 0), r=0.03, base=True, parent=e)
    wall = [(-0.2, 0), (0.2, 0), (0.2, 0.26), (0, 0.44), (-0.2, 0.26)]
    st.extrude(wall, 0.42, "bone", (-0.24, 0, 0.08), (deg(90), 0, 0), r=0.012, parent=e)
    roof = [(-0.29, 0.2), (0, 0.46), (0.29, 0.2), (0.29, 0.28), (0, 0.55), (-0.29, 0.28)]
    st.extrude(roof, 0.5, "orange", (-0.24, 0, 0.08), (deg(90), 0, 0), r=0.012, parent=e)
    st.box((0.11, 0.03, 0.17), "slate", (-0.24, -0.215, 0.08), r=0.01, seg=2, base=True, parent=e)
    coins = [st.cyl(0.2, 0.085, "brass", (0.25, 0, 0.1 + i * 0.09), r=0.02, n=48, base=True, parent=e) for i in range(len(GATES))]
    return e, coins


def build(st):
    stand(st, 5.7, 3.4)
    # the belt
    st.box((5.3, 1.05, 0.2), "bone", (0, Y, 0), r=0.06, base=True)
    st.box((5.2, 0.84, 0.05), "rubber", (0, Y, 0.18), r=0.02, base=True)
    ribs = [st.box((0.05, 0.8, 0.02), "slate", r=0.008, seg=1) for _ in range(10)]
    # the contract, with a line for each rule
    page = leaf(st, 1.75, 2.3, 0, loc=(-1.75, 1.05, 1.22), rot=(deg(-9), 0, deg(7)), thick=0.09)
    st.box((1.2, 0.6, 0.12), "slate", (-1.75, 1.1, 0), (0, 0, deg(7)), r=0.04, base=True)
    st.box((0.9, 0.03, 0.12), "slate", (-0.3, -0.055, 0.92), r=0.012, seg=2, parent=page)
    lines = []
    for i in range(len(GATES)):
        z = 0.52 - i * 0.42
        st.box((0.22, 0.03, 0.22), "slate", (-0.6, -0.055, z), r=0.03, seg=2, parent=page)
        on = st.box((0.24, 0.05, 0.24), st.glow(CYAN, 1.2), (-0.6, -0.06, z), r=0.03, seg=2, parent=page)
        st.box((0.92, 0.03, 0.07), "stone", (0.12, -0.055, z + 0.05), r=0.01, seg=1, parent=page)
        st.box((0.6, 0.03, 0.07), "stone", (-0.04, -0.055, z - 0.08), r=0.01, seg=1, parent=page)
        lines.append(on)
    st.cyl(0.17, 0.05, "orange", (0.55, -0.06, -0.86), (deg(90), 0, 0), r=0.015, n=48, parent=page)
    # an arm over the belt for each rule; the coin comes down from it
    lamps = []
    for x in GATES:
        st.box((0.34, 0.3, 1.45), "bone", (x, Y + 0.78, 0), r=0.06, base=True)
        st.box((0.36, 1.35, 0.28), "bone", (x, Y + 0.26, 1.3), r=0.07, base=True)
        st.box((0.4, 0.2, 0.32), "slate", (x, Y - 0.4, 1.28), r=0.05, base=True)
        st.cyl(0.24, 0.14, "graphite", (x, Y, 1.25), r=0.03, n=48)
        lamps.append(st.box((0.05, 0.62, 0.11), st.glow(CYAN, 1.6), (x - 0.175, Y + 0.14, 1.44), r=0.015, seg=2))
    sales = [sale(st) for _ in range(4)]
    shoot(st, (0, 0, 0.95), -20)

    def pose(t):
        for i, o in enumerate(ribs):
            o.location = (-2.5 + ((i + t * PITCH / 0.5) % 10) * 0.5, Y, 0.235)
        lit = [False] * len(GATES)
        for n, (e, coins) in enumerate(sales):
            x = START - PITCH + (n + t) * PITCH          # each one takes the place of the next when the lap ends
            into, out = ease(span(x, -2.35, -1.95)), 1 - ease(span(x, 2.1, 2.5))
            k = min(into, out)
            e.location, e.scale = (x, Y, 0.235), (max(0.01, k),) * 3
            show(e, k > 0.02)
            for i, (coin, gate) in enumerate(zip(coins, GATES)):
                passed = span(x + 0.25, gate - 0.02, gate + 0.2)
                fall = ease(passed) ** 2
                coin.location = (0.25, 0, 0.14 + i * 0.09 + 0.85 * (1 - fall))
                if k > 0.02:
                    show(coin, passed > 0)
                if abs(x + 0.25 - gate) < 0.34 and k > 0.02:
                    lit[i] = True
        for lamp, on, yes in zip(lamps, lines, lit):
            show(lamp, yes)
            show(on, yes)

    return pose
