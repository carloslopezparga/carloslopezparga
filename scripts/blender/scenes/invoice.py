"""From sheet to invoice: a project's items pile up next to its total. If they fall short, one was left out, and the gap says how big."""
import math

from scenes._small import arc, deg, shoot, stand, tick
from studio import CYAN, ORANGE, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 66
FPS = 14
STILL = 0.66
ITEMS = (0.56, 0.3, 0.46, 0.38)      # the ones in the block, by size
LOST = 0.26                          # the small one, written further down
TOTAL = sum(ITEMS) + LOST
PILE, WHOLE = (0.62, -0.25), (1.86, -0.25)
WIDE = 0.78
FOOT = 0.22


def build(st):
    stand(st, 5.6, 3.3)
    # the project's sheet: a block of items and, lower and on its own, one more
    A, TURN = (-1.55, 0.3, 0.1), 12
    page = st.empty(A, (deg(-9), 0, deg(TURN)))
    st.box((2.0, 0.12, 3.0), "chalk", (0, 0, 0), r=0.05, seg=5, base=True, parent=page)
    st.box((1.8, 0.04, 0.22), "slate", (0, -0.055, 2.66), r=0.03, base=True, parent=page)
    st.box((1.3, 0.6, 0.12), "slate", (A[0], A[1] + 0.05, 0), (0, 0, deg(TURN)), r=0.04, base=True)
    rows = [2.36 - i * 0.29 for i in range(4)] + [0.52]
    for z in rows + [0.98, 0.75, 0.29]:
        st.box((0.72 if z > 1.2 or z == 0.52 else 0.5, 0.03, 0.09), "stone", (-0.42 if z > 1.2 or z == 0.52 else -0.53, -0.06, z), r=0.012, seg=2, parent=page)
    for z in rows:
        st.box((0.56, 0.02, 0.17), "slab2", (0.52, -0.055, z), r=0.012, seg=1, parent=page)
    st.box((1.7, 0.03, 0.03), "slate", (0, -0.06, 1.21), r=0.01, seg=1, parent=page)

    def at(x, z, out):
        c, s = math.cos(deg(TURN)), math.sin(deg(TURN))
        y = -out * math.cos(deg(9)) + z * math.sin(deg(9))
        h = z * math.cos(deg(9)) + out * math.sin(deg(9))
        return (A[0] + x * c - y * s, A[1] + x * s + y * c, A[2] + h)

    # two piles on one base: the items, one by one, and the total, in one piece
    st.box((2.5, 1.15, FOOT), "slate", ((PILE[0] + WHOLE[0]) / 2, PILE[1], 0), r=0.06, seg=4, base=True)
    for x, y in (PILE, WHOLE):
        st.box((WIDE + 0.12, WIDE + 0.12, 0.03), "graphite", (x, y, FOOT - 0.01), r=0.01, seg=2, base=True)
    st.box((WIDE, WIDE, TOTAL), "cyan", (*WHOLE, FOOT + 0.02), r=0.05, seg=4, base=True)
    pieces, floor = [], FOOT + 0.02
    for n, h in enumerate(ITEMS + (LOST,)):
        e = st.empty()
        warm = st.box((WIDE, WIDE, h - 0.02), "orange", (0, 0, 0), r=0.04, seg=4, parent=e)
        cool = st.box((WIDE, WIDE, h - 0.02), "cyan", (0, 0, 0), r=0.04, seg=4, parent=e)
        pieces.append((e, warm, cool, at(0.52, rows[n], 0.1), (*PILE, floor + h / 2), h))
        floor += h
    # the gap: exactly the size of what is missing
    gap = st.empty((*PILE, floor - LOST / 2))
    e = WIDE / 2
    for a, b in (((-e, -e), (e, -e)), ((e, -e), (e, e)), ((e, e), (-e, e)), ((-e, e), (-e, -e))):
        for z in (-LOST / 2 + 0.03, LOST / 2 - 0.02):
            st.tube([(*a, z), (*b, z)], 0.016, st.glow(ORANGE, 2.0), parent=gap, smooth=False)
    # a rule laid across: level only when both are the same
    level = st.empty((*WHOLE, floor + 0.05))
    st.box((2.3, 0.3, 0.12), "bone", (-(WHOLE[0] - PILE[0]) / 2, 0, 0), r=0.04, parent=level)
    signs = [st.box((0.5, 0.05, 0.075), st.glow(c, 1.8), (-(WHOLE[0] - PILE[0]) / 2, -0.15, 0), r=0.02, seg=2, parent=level) for c in (ORANGE, CYAN)]
    ok = st.empty(((PILE[0] + WHOLE[0]) / 2, PILE[1] - 0.05, floor + 0.62))
    st.cyl(0.36, 0.1, "cyan", (0, 0, 0), (deg(90), 0, 0), r=0.03, n=64, parent=ok)
    tick(st, 0.36, ok, (-0.01, -0.09, 0.01), "chalk", 0.036)
    shoot(st, (0, 0, 1.25), -10)
    lean = math.atan2(LOST, WHOLE[0] - PILE[0] + WIDE / 2)

    def pose(t):
        clear = ease(span(t, 0.9, 0.96))
        fits = t > 0.77                                         # the second time the rule comes down, it is level
        for n, (e, warm, cool, p, q, h) in enumerate(pieces):
            a = 0.03 + n * 0.08 if n < len(ITEMS) else 0.57
            k = ease(span(t, a, a + 0.14))
            flat = (0.52 / WIDE, 0.05 / WIDE, 0.15 / (h - 0.02))
            grow = ease(span(k, 0.15, 0.8))
            land = bump(t, a + 0.15, 0.03)
            e.location = arc(p, q, k, 0.55 if n < len(ITEMS) else 0.95)
            e.rotation_euler = (deg(-9) * (1 - grow), 0, deg(TURN) * (1 - grow))
            e.scale = tuple((f + (1 - f) * grow) * (1 - clear if i < 2 else 1) for i, f in enumerate(flat))
            e.scale = (e.scale[0] * (1 + 0.03 * land), e.scale[1] * (1 + 0.03 * land), e.scale[2] * (1 - 0.1 * land))
            fresh = back(span(t, 0.955, 0.995), 0.9)
            if t > 0.955:                                       # back in the sheet, for the next lap
                e.location, e.rotation_euler = p, (deg(-9), 0, deg(TURN))
                e.scale = tuple(max(0.01, f * fresh) for f in flat)
            show(e, clear < 0.97 or fresh > 0.03)
            if clear < 0.97 or fresh > 0.03:
                done = fits and t < 0.955
                show(warm, not done)
                show(cool, done)
        show(gap, 0.5 < t < 0.705)
        first = back(span(t, 0.37, 0.43), 0.7) * (1 - ease(span(t, 0.49, 0.55)))     # laid across, it leans…
        second = back(span(t, 0.72, 0.77), 0.7) * (1 - ease(span(t, 0.88, 0.93)))    # …and later it does not
        down = max(first, second)
        level.location = (*WHOLE, floor + 0.08 + 0.62 * (1 - down))
        level.rotation_euler = (0, -lean * first, 0)
        k = back(span(t, 0.33, 0.38)) * (1 - ease(span(t, 0.88, 0.93)))
        level.scale = (max(0.01, k),) * 3
        show(level, k > 0.03)
        if k > 0.03:
            show(signs[0], not fits)
            show(signs[1], fits)
        up = back(span(t, 0.78, 0.84)) * (1 - ease(span(t, 0.88, 0.92)))
        ok.scale = (max(0.01, up),) * 3
        show(ok, up > 0.03)

    return pose
