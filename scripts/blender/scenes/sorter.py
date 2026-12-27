"""Job Hunt Copilot: postings from three job boards ride a rail through a scanning ring. The good match goes on to the
drafts tray; the others drop out. Nothing leaves the tray on its own: the last step is yours."""
import math
import random

from studio import TAU, bump, ease, show, span

SIZE = (1600, 800)
FRAMES = 72
STEP = 1.5                   # distance between postings
KINDS = 3                    # one in three is a match
RING_X, RAIL_Z, RAIL_Y = -0.35, 0.95, 0.25
W, H = 1.0, 1.32


def posting(st, accent, seed, match=False):
    """A sheet: header, a few lines of text and a tab in the colour of its board."""
    rnd = random.Random(seed)
    e = st.empty()
    st.box((0.05, W, H), "chalk", (0, 0, 0), r=0.022, seg=3, base=True, parent=e)
    x = -0.03
    st.box((0.02, 0.24, 0.24), accent, (x, 0.3, H - 0.34), r=0.01, seg=2, base=True, parent=e)
    st.box((0.02, 0.42, 0.075), "graphite", (x, -0.1, H - 0.2), r=0.008, seg=1, base=True, parent=e)
    st.box((0.02, 0.3, 0.05), "stone", (x, -0.04, H - 0.32), r=0.008, seg=1, base=True, parent=e)
    for i in range(5):
        w = rnd.uniform(0.5, 0.78)
        st.box((0.02, w, 0.045), "stone", (x, 0.4 - w / 2, H - 0.52 - i * 0.13), r=0.008, seg=1, base=True, parent=e)
    if match:
        st.box((0.07, 0.3, 0.11), "cyan", (0, -0.28, H - 0.03), r=0.02, seg=2, base=True, parent=e)
    return e


def build(st):
    st.box((10.8, 5.4, 0.3), "slab", (0, 0, -0.3), r=0.14, seg=6, base=True)

    # the three boards: one cabinet, three drawers
    cab = st.empty((-4.15, RAIL_Y, 0))
    st.box((1.5, 1.9, 2.75), "bone", (0, 0, 0), r=0.12, seg=6, base=True, parent=cab)
    st.box((0.08, 1.3, 1.6), "rubber", (0.74, 0, RAIL_Z - 0.12), r=0.03, base=True, parent=cab)
    for i, c in enumerate(("orange", "brass", "stone")):
        st.box((1.12, 0.1, 0.62), c, (-0.05, -0.93, 0.3 + i * 0.76), r=0.04, base=True, parent=cab)
        st.box((0.4, 0.09, 0.07), "graphite", (-0.05, -1.0, 0.68 + i * 0.76), r=0.025, base=True, parent=cab)

    # rail
    x0, x1 = -3.5, 4.0
    for s in (-1, 1):
        st.box((x1 - x0, 0.09, 0.14), "steel", ((x0 + x1) / 2, RAIL_Y + s * 0.2, RAIL_Z - 0.18), r=0.03, base=True)
    for i in range(4):
        st.box((0.14, 0.56, RAIL_Z - 0.18), "slate", (-2.6 + i * 1.95, RAIL_Y, 0), r=0.03, base=True)
    sleepers = [st.box((0.09, 0.32, 0.05), "slate", r=0.015, seg=2) for _ in range(int((x1 - x0) / (STEP / 5)))]

    # scanning ring, on its stand, with the score it gives
    glow = st.glow("#3FD0E0", 2.2, key="ring")
    c = (RING_X, RAIL_Y, RAIL_Z + 0.68)
    st.torus(1.16, (0.14, 0.17, 0.05), "bone", c, (0, math.pi / 2, 0), n=128, square=True)
    st.torus(1.0, (0.03, 0.13, 0.01), glow, c, (0, math.pi / 2, 0), n=128, square=True)
    st.box((0.7, 1.5, 0.3), "slate", (RING_X, RAIL_Y, 0), r=0.07, base=True)
    st.box((0.34, 0.5, 0.42), "bone", (RING_X, RAIL_Y, 0.2), r=0.05, base=True)
    st.box((0.16, 0.42, 1.76), "graphite", (RING_X + 0.1, RAIL_Y - 1.62, 0), r=0.05, base=True)
    meter = [(st.glow("#3FD0E0", 0.2, key=f"m{i}"), st.glow("#FF6A2B", 0.2, key=f"n{i}")) for i in range(8)]
    cells = []
    for i in range(8):
        pair = [st.box((0.05, 0.28, 0.13), m, (RING_X + 0.01, RAIL_Y - 1.62, 0.16 + i * 0.19), r=0.02, seg=2, base=True)
                for m in meter[i]]
        cells.append(pair)

    # bin for the ones that do not fit: a low tray in front of the rail
    bx, by = 1.55, -1.5
    st.box((2.42, 1.42, 0.1), "slate", (bx, by, 0.01), r=0.01, base=True)
    for dx, dy, sx, sy in ((0, 0.7, 2.5, 0.09), (0, -0.7, 2.5, 0.09), (1.2, 0, 0.09, 1.5), (-1.2, 0, 0.09, 1.5)):
        st.box((sx, sy, 0.42), "orange", (bx + dx, by + dy, 0), r=0.03, base=True)
    rnd = random.Random(8)
    for i in range(5):
        e = posting(st, ("orange", "brass", "stone")[i % 3], 40 + i)
        e.location = (bx + rnd.uniform(-0.45, 0.15) + 0.6, by + rnd.uniform(-0.12, 0.12), 0.13 + i * 0.05)
        e.rotation_euler = (0, -math.pi / 2, rnd.uniform(-0.25, 0.25))

    # drafts tray
    tx = 4.25
    st.box((1.5, 1.6, 0.9), "bone", (tx, RAIL_Y, 0), r=0.09, base=True)
    st.box((1.56, 1.66, 0.1), "cyan_deep", (tx, RAIL_Y, 0.62), r=0.03, base=True)
    st.box((0.1, 1.5, 1.05), "bone", (tx + 0.7, RAIL_Y, 0.85), r=0.04, base=True)
    GAP = 0.23
    filed = []
    for i in range(6):
        e = posting(st, "cyan", 70 + i, match=True)
        filed.append(e)

    riders = []
    lap = STEP * KINDS
    for i in range(9):
        k = i % KINDS
        riders.append((posting(st, ("cyan", "orange", "brass")[k], k, match=False), i, k))
    tabs = []
    for i in range(3):
        tabs.append(st.box((0.07, 0.3, 0.11), "cyan", r=0.02, seg=2))

    st.rig(radius=7, target=(0, 0, 1.2), floor=-0.3)
    st.camera(target=(0.0, -0.1, 0.92), azimuth=-34, elevation=24, distance=34, lens=85, fstop=2.8,
              focus=(RING_X, RAIL_Y - 0.6, 1.2))
    DROP = 1.55              # where the others leave the rail
    END = tx - 0.55

    def pose(t):
        run = t * lap
        for i, s in enumerate(sleepers):
            s.location = (x0 + (i * STEP / 5 + run) % (len(sleepers) * STEP / 5), RAIL_Y, RAIL_Z - 0.1)
        used = 0
        for e, i, k in riders:
            x = x0 - 0.9 + i * STEP + run - 3 * STEP
            y, z, rx = RAIL_Y, RAIL_Z, 0.0
            visible = x > x0 - 0.35
            if k == 0:                                   # the match: straight on, and into the tray
                if x > END:
                    visible = False
            else:                                        # not a match: tips over the front rail
                f = span(x, DROP - 0.25, DROP + 0.95)
                if f > 0:
                    x = DROP - 0.25 + 0.55 * f
                    a = ease(min(1, f * 1.3))
                    rx = a * math.radians(98)
                    y = RAIL_Y - 0.25 * a - 0.95 * f * f
                    z = RAIL_Z + 0.25 * math.sin(math.pi * min(1, f * 1.2)) - 0.72 * f ** 2.2
                    visible = visible and f < 0.995
            e.location, e.rotation_euler = (x, y, z), (rx, 0, 0)
            show(e, visible)
            if k == 0 and used < len(tabs):
                on = ease(span(x, RING_X + 0.1, RING_X + 0.4))
                tabs[used].location = (x, RAIL_Y - 0.28, RAIL_Z + H + 0.03)
                tabs[used].scale = (1, 1, max(0.01, on))
                tabs[used].hide_render = not (visible and on > 0.02)
                used += 1
        # the tray moves up one place when a new draft arrives
        land = ((END - (x0 - 0.9 - 3 * STEP)) / lap) % 1
        s = (t - land) % 1
        for i, e in enumerate(filed):
            shift = ease(span(s, 0.62, 0.95))
            x = END + (i + shift) * GAP
            e.location = (x, RAIL_Y, RAIL_Z - 0.02)
            show(e, x < tx + 0.62)
        # ring and meter
        hit = [((RING_X - (x0 - 0.9 - 3 * STEP) - i * STEP) / lap) % 1 for i in range(KINDS)]
        st.set_glow(glow, 0.9 + 3.2 * max(bump(t, h, 0.1) for h in hit))
        for i, (cy, og) in enumerate(cells):
            lvl_match = bump(t, (hit[0] + 0.05) % 1, 0.17) * 8
            lvl_other = max(bump(t, (hit[1] + 0.05) % 1, 0.15) * 3, bump(t, (hit[2] + 0.05) % 1, 0.15) * 2)
            is_match = lvl_match > lvl_other
            level = max(lvl_match, lvl_other)
            cy.hide_render, og.hide_render = not is_match, is_match
            st.set_glow(meter[i][0], 2.2 if i < level else 0.05)
            st.set_glow(meter[i][1], 2.2 if i < level else 0.05)

    return pose
