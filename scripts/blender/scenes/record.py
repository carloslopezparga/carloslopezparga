"""Handover demo: a property record that will not let you sign until every required field is in. When the last one
lands, the barrier opens and the handover goes through to renovations."""
import math

from studio import TAU, back, bump, ease, show, span

SIZE = (1600, 800)
FRAMES = 72
FIELDS = 5
STILL = 0.62                 # the still frame: record complete, barrier open


def house(st, loc, k=1.0, parent=None):
    e = st.empty(loc, parent=parent)
    e.scale = (k, k, k)
    st.box((1.7, 1.4, 1.15), "bone", (0, 0, 0), r=0.04, base=True, parent=e)
    roof = [(-1.02, 0), (0, 0.86), (1.02, 0), (0.86, -0.06), (0, 0.66), (-0.86, -0.06)]
    st.extrude(roof, 1.6, "orange", (0, 0, 1.17), (math.pi / 2, 0, 0), r=0.02, parent=e)
    st.extrude([(-0.84, 0), (0, 0.7), (0.84, 0)], 1.36, "bone", (0, 0, 1.14), (math.pi / 2, 0, 0), r=0.01, parent=e)
    st.box((0.34, 0.06, 0.66), "slate", (-0.35, -0.7, 0), r=0.02, base=True, parent=e)
    win = st.glow("#FFD9A0", 0.6, key="win")
    for x in (0.36,):
        st.box((0.5, 0.05, 0.42), "graphite", (x, -0.7, 0.42), r=0.02, base=True, parent=e)
        for dx in (-0.115, 0.115):
            st.box((0.19, 0.05, 0.33), win, (x + dx, -0.712, 0.465), r=0.01, seg=2, base=True, parent=e)
    st.box((0.22, 0.22, 0.5), "stone", (0.5, 0.25, 1.4), r=0.02, base=True, parent=e)
    return e, win


def build(st):
    st.box((10.8, 5.4, 0.3), "slab", (0, 0, -0.3), r=0.14, seg=6, base=True)
    house(st, (-3.55, 0.55, 0.0), 1.25)
    st.box((2.7, 2.4, 0.08), "slab2", (-3.55, 0.45, 0), r=0.03, base=True)

    # the record: a board with a slot per required field
    bd = st.empty((-0.35, 0.75, 0), (math.radians(-12), 0, math.radians(-6)))
    st.box((2.5, 0.16, 2.95), "bone", (0, 0, 0.1), r=0.07, seg=5, base=True, parent=bd)
    st.box((0.9, 0.2, 0.2), "slate", (0, 0, 2.95), r=0.05, base=True, parent=bd)
    slots, marks = [], []
    for i in range(FIELDS):
        z = 2.45 - i * 0.49
        st.box((2.1, 0.05, 0.34), "graphite", (0, -0.075, z), r=0.03, parent=bd)
        st.box((1.24, 0.03, 0.07), "slate", (-0.28, -0.1, z), r=0.015, seg=2, parent=bd)
        chip = st.empty(parent=bd)
        st.box((1.98, 0.09, 0.28), "cyan", (0, 0, 0), r=0.05, parent=chip)
        st.box((0.9, 0.03, 0.06), "chalk", (-0.36, -0.045, 0), r=0.015, seg=2, parent=chip)
        st.tube([(0.62, -0.055, 0.0), (0.7, -0.055, -0.07), (0.84, -0.055, 0.08)], 0.022, "chalk", parent=chip, smooth=False)
        slots.append((chip, z))
    # barrier
    gx = 2.25
    st.box((0.5, 0.5, 1.25), "bone", (gx, -0.95, 0), r=0.07, base=True)
    st.box((0.56, 0.56, 0.1), "slate", (gx, -0.95, 1.22), r=0.03, base=True)
    red, green = st.glow("#FF6A2B", 2.0, key="stop"), st.glow("#3FD0E0", 0.1, key="go")
    st.ball(0.1, red, (gx - 0.1, -1.22, 1.02), sub=3)
    st.ball(0.1, green, (gx - 0.1, -1.22, 0.72), sub=3)
    arm = st.empty((gx, -0.62, 1.02))
    for i in range(6):
        st.box((0.12, 0.4, 0.14), "orange" if i % 2 == 0 else "chalk", (0, 0.2 + i * 0.4, 0), r=0.02, parent=arm)
    st.box((0.34, 0.3, 1.0), "slate", (gx, 2.0, 0), r=0.05, base=True)
    # road, and the folder that goes through
    st.box((5.6, 1.35, 0.06), "slab2", (2.3, 0.72, 0), r=0.025, base=True)
    for i in range(7):
        st.box((0.36, 0.07, 0.02), "stone", (0.15 + i * 0.72, 0.72, 0.055), r=0.008, seg=1, base=True)
    folder = st.empty()
    st.box((1.0, 0.86, 0.09), "cyan_deep", (0, 0, 0.1), r=0.03, base=True, parent=folder)
    st.box((0.92, 0.78, 0.1), "chalk", (0.02, 0, 0.17), r=0.02, base=True, parent=folder)
    st.box((1.0, 0.86, 0.05), "cyan", (0, 0, 0.26), r=0.02, base=True, parent=folder)
    st.box((0.34, 0.5, 0.02), "chalk", (0.1, 0, 0.305), r=0.01, seg=2, base=True, parent=folder)
    for dx in (-0.32, 0.32):
        for dy in (-0.33, 0.33):
            st.cyl(0.1, 0.1, "graphite", (dx, dy, 0.1), (math.pi / 2, 0, 0), r=0.02, n=40, parent=folder)
    # renovations: a workbench with the tools ready
    wx = 4.5
    st.box((1.5, 2.2, 0.9), "bone", (wx, 1.0, 0), r=0.07, base=True)
    st.box((0.9, 1.2, 0.72), "rubber", (wx - 0.42, 0.72, 0.05), r=0.03, base=True)
    st.box((1.58, 2.28, 0.12), "slate", (wx, 1.0, 0.9), r=0.03, base=True)
    st.cyl(0.24, 0.5, "orange", (wx + 0.25, 1.65, 1.02), r=0.04, n=64, base=True)
    st.cyl(0.25, 0.06, "steel", (wx + 0.25, 1.65, 1.5), r=0.02, n=64, base=True)
    st.box((0.14, 0.9, 0.12), "brass", (wx - 0.3, 0.75, 1.02), (0, 0, 0.35), r=0.03, base=True)
    st.box((0.34, 0.2, 0.2), "steel", (wx - 0.46, 1.17, 1.02), (0, 0, 0.35), r=0.03, base=True)

    st.rig(radius=7, target=(0, 0, 1.2), floor=-0.3)
    st.camera(target=(0, 0, 1.1), azimuth=-14, elevation=23, distance=35, lens=86, fstop=3.0, focus=(-0.2, 0.3, 1.4))

    def pose(t):
        # fields land one by one, hold while the barrier is open, and leave together
        for i, (chip, z) in enumerate(slots):
            a = 0.04 + i * 0.095
            k = span(t, a, a + 0.1)
            out = ease(span(t, 0.9, 0.985))
            chip.location = (0, -0.11 - 1.1 * (1 - back(k)) - 0.0, z + 0.5 * (1 - ease(k)))
            chip.scale = (1 - out, 1, 1 - out) if out else (1, 1, 1)
            show(chip, k > 0.02 and out < 0.98)
        full = span(t, 0.5, 0.6)
        close = span(t, 0.86, 0.95)
        arm.rotation_euler = (math.radians(82) * (back(full, 0.8) - ease(close)), 0, 0)
        st.set_glow(red, 0.1 + 2.4 * (1 - (1 if 0.5 < t < 0.93 else 0)))
        st.set_glow(green, 0.1 + 2.6 * (1 if 0.5 < t < 0.93 else 0))
        go = ease(span(t, 0.56, 0.86))
        folder.location = (0.95 + 3.2 * go, 0.72, 0.05)
        grow = ease(span(t, 0.94, 1.0)) if t > 0.5 else 1
        if t > 0.94:
            folder.location = (0.95, 0.72, 0.05)
        folder.scale = (max(0.01, grow),) * 3 if t > 0.94 else (1, 1, 1)
        show(folder, not 0.86 < t < 0.945)

    return pose
