"""Oleacarb: olive pits go into a rotary kiln and come out as hard carbon, the anode of a sodium-ion battery."""
import math
import random

from studio import TAU, bump

SIZE = (1600, 800)
FRAMES = 60
TILT = math.radians(5)


def build(st):
    rnd = random.Random(12)
    st.box((11.0, 5.2, 0.3), "slab", (0, 0, -0.3), r=0.14, seg=6, base=True)

    # pits: a heap, and a small belt that lifts them to the kiln
    def pit(loc, rot, k=1.0, parent=None):
        o = st.ball(0.17 * k, "pit", loc, scale=(1.55, 0.95, 0.95), sub=3, parent=parent)
        o.rotation_euler = rot
        return o

    hx = -4.55
    st.box((1.42, 1.82, 0.16), "bone", (hx, 0, 0.01), r=0.02, base=True)
    for dx, dy, sx, sy in ((-0.7, 0, 0.1, 1.9), (0, 0.9, 1.5, 0.1), (0, -0.9, 1.5, 0.1)):
        st.box((sx, sy, 0.62), "bone", (hx + dx, dy, 0), r=0.04, base=True)
    placed = []
    for layer in range(5):
        spread = 0.6 - layer * 0.1        # inside the walls, pits included
        for _ in range(60 - layer * 8):
            p = (hx + 0.08 + rnd.uniform(-spread * 0.68, spread * 0.8), rnd.uniform(-spread, spread), 0.3 + layer * 0.17)
            if all(math.dist(p, q) > 0.17 for q in placed):
                placed.append(p)
                pit(p, (rnd.uniform(0, TAU), rnd.uniform(-0.5, 0.5), rnd.uniform(0, TAU)))
    a, b = (-3.95, 0.35), (-2.35, 2.05)                       # belt, in the vertical plane
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    belt = st.empty(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), (0, -ang, 0))
    st.box((L + 0.3, 0.7, 0.12), "rubber", (0, 0, 0), r=0.055, parent=belt)
    for s in (-1, 1):
        st.box((L + 0.36, 0.07, 0.22), "bone", (0, s * 0.39, 0.01), r=0.03, parent=belt)
    st.box((0.14, 0.7, 1.35), "slate", (-2.75, 0, 0), r=0.03, base=True)
    GAP = L / 6
    climbers = []
    for i in range(6):
        e = st.empty(parent=belt)
        st.box((0.05, 0.64, 0.12), "slate", (-0.14, 0, 0.1), r=0.015, seg=2, parent=e)
        for k, (dy, rz) in enumerate(((-0.17, 0.4), (0.17, -0.7))):
            pit((0.05, dy, 0.17), (0, 0, rz), parent=e)
        climbers.append(e)

    # the kiln
    KX, KZ, KL, R = 0.35, 1.62, 4.3, 0.74
    kiln = st.empty((KX, 0, KZ), (0, TILT, 0))
    drum = st.empty(parent=kiln)
    st.cyl(R, KL, "steel", (0, 0, 0), (0, math.pi / 2, 0), r=0.04, n=128, parent=drum)
    hot = [st.glow("#FF6A2B", 1.5, key=f"hot{i}") for i in range(5)]
    for i in range(5):
        st.torus(R + 0.005, (0.012, 0.13, 0.006), hot[i], (-1.0 + i * 0.5, 0, 0), (0, math.pi / 2, 0), n=128, square=True,
                 parent=drum)
    for x in (-1.62, 1.62):
        st.torus(R + 0.05, (0.07, 0.12, 0.03), "bone", (x, 0, 0), (0, math.pi / 2, 0), n=128, square=True, parent=drum)
    ring = st.gear(R + 0.02, 36, 0.16, "brass", (-1.98 + 0.62, 0, 0), (0, math.pi / 2, 0), tooth=0.09, hole=0.8, parent=drum)
    for i in range(8):
        for x in (-1.85, 1.25, 1.9):
            an = TAU * i / 8
            st.cyl(0.035, 0.03, "graphite", (x, (R + 0.008) * math.cos(an), (R + 0.008) * math.sin(an)),
                   (an - math.pi / 2, 0, 0), r=0.008, n=16, parent=drum)
    for x in (-1.62, 1.62):
        z = KZ - x * math.sin(TILT)
        st.box((0.5, 1.5, z - R - 0.12), "slate", (KX + x, 0, 0), r=0.06, base=True)
        for s in (-1, 1):
            st.cyl(0.14, 0.3, "steel", (KX + x, s * 0.42, z - R - 0.02), (0, math.pi / 2, 0), r=0.02, n=48)
    st.cyl(0.92, 0.42, "bone", (KX - KL / 2 - 0.02, 0, KZ + KL / 2 * math.sin(TILT)), (0, math.pi / 2 + TILT, 0), r=0.08, n=128)
    st.cyl(0.92, 0.42, "bone", (KX + KL / 2 + 0.02, 0, KZ - KL / 2 * math.sin(TILT)), (0, math.pi / 2 + TILT, 0), r=0.08, n=128)
    st.box((0.62, 0.86, 0.5), "bone", (KX - KL / 2 - 0.1, 0, KZ + 0.9), r=0.07, base=True)
    st.cyl(0.17, 0.85, "slate", (KX + KL / 2, 0.1, KZ + 0.55), r=0.03, n=64, base=True)

    # carbon: it falls into a tray
    tx = 3.45
    st.box((1.42, 1.62, 0.14), "graphite", (tx, 0, 0.01), r=0.02, base=True)
    for dx, dy, sx, sy in ((0.7, 0, 0.09, 1.7), (-0.7, 0, 0.09, 1.7), (0, 0.8, 1.5, 0.09), (0, -0.8, 1.5, 0.09)):
        st.box((sx, sy, 0.45), "bone", (tx + dx, dy, 0), r=0.035, base=True)
    for _ in range(120):
        r = abs(rnd.gauss(0, 0.32))
        an = rnd.uniform(0, TAU)
        x, y = min(0.58, r) * math.cos(an), min(0.68, r * 1.2) * math.sin(an)
        s = rnd.uniform(0.09, 0.17)
        st.box((s, s * rnd.uniform(0.7, 1.1), s * 0.8), "carbon", (tx + x, y, 0.2 + max(0, 0.42 - r * 0.9) * rnd.random()),
               (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)), r=0.018, seg=2)
    falling = []
    for i in range(10):
        s = rnd.uniform(0.1, 0.15)
        falling.append((st.box((s, s, s * 0.8), "carbon", r=0.018, seg=2), rnd.uniform(-0.12, 0.2), rnd.uniform(-0.25, 0.25),
                        rnd.uniform(0, 3), i / 10))

    # the battery it is for
    cell = st.empty((4.75, -1.15, 0))
    st.cyl(0.62, 0.14, "slate", (0, 0, 0), r=0.03, n=96, base=True, parent=cell)
    st.cyl(0.46, 1.5, "bone", (0, 0, 0.14), r=0.06, n=96, base=True, parent=cell)
    st.cyl(0.19, 0.14, "steel", (0, 0, 1.63), r=0.03, n=64, base=True, parent=cell)
    charge = []
    for i in range(5):
        m = st.glow("#3FD0E0", 1.0, key=f"q{i}")
        st.cyl(0.472, 0.17, m, (0, 0, 0.36 + i * 0.225), r=0.02, n=96, base=True, parent=cell)
        charge.append(m)

    st.rig(radius=7, target=(0, 0, 1.2), floor=-0.3)
    st.camera(target=(0, -0.1, 1.1), azimuth=-20, elevation=23, distance=35, lens=86, fstop=3.0, focus=(0.2, -0.8, 1.5))

    def pose(t):
        for i, e in enumerate(climbers):
            e.location = (-L / 2 + (i + t * 2) % 6 * GAP, 0, 0)
        drum.rotation_euler = (t * TAU / 4, 0, 0)
        for i, m in enumerate(hot):
            st.set_glow(m, 1.6 + 1.3 * math.sin(TAU * (t - i / 5)))
        z0 = KZ - KL / 2 * math.sin(TILT) - 0.62
        for o, dx, dy, a0, ph in falling:
            u = (t * 2 + ph) % 1
            o.location = (KX + KL / 2 + 0.25 + dx + 0.62 * u, dy, z0 - (z0 - 0.35) * u * u)
            o.rotation_euler = (a0 + u * 4, a0 * 2 + u * 3, 0)
        for i, m in enumerate(charge):
            st.set_glow(m, 0.12 + 2.0 * max(bump(t, 0.12 + i * 0.13, 0.12), 0.5 * bump(t, 0.72, 0.16)))

    return pose
