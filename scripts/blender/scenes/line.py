"""Hero: the line. Loose, crooked pieces go in; one machine; equal pieces come out, and an arm stacks them."""
import math
import random

from studio import TAU, bump, ease, reach, show, span

SIZE = (1600, 660)
PITCH, KINDS = 1.5, 3           # distance between pieces, and how many different ones before it repeats
FRAMES = 72                     # one lap = KINDS pieces
Y, Z, W = 1.0, 0.86, 1.0        # the belt: depth, height of its surface, width
X0, X1 = -7.2, 4.35             # its ends
MX = -1.2                       # the machine
CUBE = 0.62


def build(st):
    rnd = random.Random(11)
    st.box((17.4, 6.1, 0.3), "slab", (0, -0.35, -0.3), r=0.14, seg=6, base=True)
    st.text("CARLOS LÓPEZ PARGA", size=2.18, depth=0.52, material="letters", loc=(-0.25, -2.3, 0.02), r=0.022,
            tracking=1.03)
    # the full stop of the brand: a small orange square
    st.box((0.34, 0.5, 0.34), "orange", (7.72, -2.3, 0.0), r=0.03, base=True)

    # ── conveyor
    cx, L = (X0 + X1) / 2, X1 - X0
    for s in (-1, 1):
        st.box((L + 0.5, 0.1, 0.34), "bone", (cx, Y + s * (W / 2 + 0.08), Z - 0.17), r=0.045)
    st.box((L + 0.3, W, 0.2), "rubber", (cx, Y, Z - 0.13), r=0.09, seg=6)
    for i in range(6):
        x = X0 + 0.6 + i * (L - 1.2) / 5
        for s in (-1, 1):
            st.cyl(0.075, Z - 0.3, "steel", (x, Y + s * 0.42, 0), r=0.01, n=24, base=True)
            st.cyl(0.17, 0.06, "slate", (x, Y + s * 0.42, 0), r=0.015, n=32, base=True)
    step = PITCH / 3
    ribs = [st.box((0.05, W - 0.06, 0.03), "slate", r=0.012, seg=2) for _ in range(int((L + 0.1) / step))]
    wheels = [st.cyl(0.13, 0.04, "steel", (X0 + (i + 0.5) * L / 9, Y - W / 2 - 0.14, Z - 0.17),
                     (math.pi / 2, 0, 0), r=0.01, n=6) for i in range(9)]

    # ── the hopper everything falls from
    h = st.empty((X0 + 0.35, Y, 0))
    st.box((1.5, 1.35, 0.95), "slab2", (0, 0, Z + 0.5), r=0.08, base=True, parent=h)
    st.box((1.06, 1.42, 0.5), "rubber", (0.32, 0, Z + 0.32), r=0.04, base=True, parent=h)
    st.box((1.62, 1.47, 0.12), "orange", (0, 0, Z + 1.42), r=0.04, base=True, parent=h)
    st.box((1.34, 1.2, 0.03), "rubber", (0, 0, Z + 1.53), r=0.01, base=True, parent=h)
    for _ in range(16):
        s = [rnd.uniform(0.2, 0.42) for _ in range(3)]
        st.box(s, rnd.choice(["orange", "orange", "stone", "bone"]),
               (rnd.uniform(-0.45, 0.45), rnd.uniform(-0.4, 0.4), Z + rnd.uniform(1.5, 1.86)),
               [rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), rnd.uniform(0, TAU)], r=0.04, parent=h)
    for s in (-1, 1):
        for q in (-1, 1):
            st.box((0.12, 0.12, Z + 0.55), "bone", (s * 0.66, q * 0.72, 0), r=0.03, base=True, parent=h)

    # ── the machine
    m = st.empty((MX, Y, 0))
    for s in (-1, 1):
        st.box((2.5, 0.32, Z + 1.1), "bone", (0, s * 0.82, 0), r=0.09, base=True, parent=m)
    st.box((2.5, 1.96, 0.86), "bone", (0, 0, Z + 0.86), r=0.13, seg=6, base=True, parent=m)
    for s in (-1, 1):
        st.box((0.05, 1.3, 0.84), "rubber", (s * 1.2, 0, Z), r=0.01, base=True, parent=m)
    st.box((1.72, 0.06, 0.92), "graphite", (0.18, -0.99, Z + 0.42), r=0.05, base=True, parent=m)
    bars = [st.box((0.15, 0.05, 0.56), st.glow("#3FD0E0", 1.7), (-0.42 + i * 0.24, -1.015, Z + 0.88), r=0.02, parent=m)
            for i in range(6)]
    lamp = st.glow("#FF6A2B", 2.0, key="lamp")
    st.cyl(0.085, 0.08, lamp, (-0.98, -0.99, Z + 1.2), (math.pi / 2, 0, 0), n=40, parent=m)
    st.cyl(0.085, 0.08, "steel", (-0.98, -0.99, Z + 0.9), (math.pi / 2, 0, 0), n=40, parent=m)
    top = Z + 1.72
    st.box((1.9, 0.7, 0.16), "slab2", (0, 0.1, top), r=0.05, base=True, parent=m)
    big = st.gear(0.56, 14, 0.2, "steel", (-0.42, 0.1, top + 0.72), (math.pi / 2, 0, 0), parent=m)
    small = st.gear(0.32, 8, 0.2, "orange", (0.56, 0.1, top + 0.55), (math.pi / 2, 0, 0), parent=m)
    for x, z in ((-0.42, 0.72), (0.56, 0.55)):
        st.cyl(0.07, 0.62, "graphite", (x, 0.1, top + z), (math.pi / 2, 0, 0), n=24, parent=m)

    # ── pieces: what comes in…
    shapes = []
    for k in range(KINDS):
        spec = []
        for j in range(3):
            s = (rnd.uniform(0.3, 0.52), rnd.uniform(0.28, 0.46), rnd.uniform(0.22, 0.42))
            spec.append((s, (-0.24, 0.2, 0.0)[j] + rnd.uniform(-0.06, 0.06), (0.1, -0.14, 0.02)[j], rnd.uniform(0, TAU),
                         rnd.uniform(0.12, 0.3), (["orange", "stone", "orange"], ["bone", "orange", "orange"],
                                                  ["orange", "orange", "stone"])[k][j], j))
        shapes.append(spec)
    raw = []
    count = math.ceil((MX - X0) / PITCH) + KINDS
    count += -count % KINDS
    for i in range(count):
        e = st.empty()
        for s, dx, dy, a, tilt, color, j in shapes[i % KINDS]:
            st.box(s, color, (dx, dy, 0 if j < 2 else 0.36), (tilt if j == 2 else 0, -tilt if j == 2 else 0, a),
                   r=0.05, base=True, parent=e)
        raw.append(e)
    # …and what goes out
    n_out = math.ceil((X1 - MX) / PITCH) + 1
    done = [st.box((CUBE,) * 3, "cyan", r=0.08, seg=5) for _ in range(n_out)]

    # ── the arm and its stack
    ax, ay = 5.55, Y + 0.05
    st.cyl(0.5, 0.18, "slab2", (ax, ay, 0), r=0.04, base=True)
    turn = st.empty((ax, ay, 0))
    st.cyl(0.36, 0.62, "bone", (0, 0, 0.18), r=0.06, base=True, parent=turn)
    A, B, SH = 1.55, 1.45, 1.02
    upper, fore = st.empty(parent=turn), st.empty(parent=turn)
    for piece, length, mat in ((upper, A, "bone"), (fore, B, "bone")):
        st.box((length, 0.24, 0.26), mat, (length / 2, 0, 0), r=0.08, parent=piece)
        st.cyl(0.21, 0.36, "orange", (0, 0, 0), (math.pi / 2, 0, 0), r=0.04, n=48, parent=piece)
    wrist = st.empty(parent=turn)
    st.cyl(0.13, 0.32, "graphite", (0, 0, 0), (math.pi / 2, 0, 0), r=0.03, n=40, parent=wrist)
    st.cyl(0.07, 0.3, "steel", (0, 0, -0.2), n=24, parent=wrist)
    st.box((0.44, 0.44, 0.07), "graphite", (0, 0, -0.36), r=0.02, parent=wrist)
    held = st.box((CUBE,) * 3, "cyan", (0, 0, -0.4 - CUBE / 2), r=0.08, seg=5, parent=wrist)
    sx = 7.35
    st.box((1.15, 1.15, 0.5), "bone", (sx, ay, 0), r=0.07, base=True)
    st.box((0.84, 0.84, 0.04), "graphite", (sx, ay, 0.49), r=0.02, base=True)
    st.box((1.22, 1.22, 0.07), "cyan_deep", (sx, ay, 0.2), r=0.03, base=True)
    LEVELS = 3
    stack = [st.box((CUBE,) * 3, "cyan", r=0.08, seg=5) for _ in range(LEVELS + 1)]
    pick, place = X1 - 0.12, 0.53 + LEVELS * CUBE    # where a cube is taken, and the height it is left at

    st.rig(radius=9, target=(0, 0, 0.8), floor=-0.3)
    st.camera(target=(0, -0.3, 0.98), azimuth=-11, elevation=23, distance=40, lens=79, fstop=2.4, focus=(0, -1.9, 0.8))

    def pose(t):
        run = t * KINDS * PITCH
        beat = (t * KINDS) % 1
        for i, r in enumerate(ribs):
            r.location = (X0 - 0.02 + (i * step + run) % (len(ribs) * step), Y, Z - 0.03)
        for w in wheels:
            w.rotation_euler = (math.pi / 2, run / PITCH * TAU / 2, 0)
        for i, e in enumerate(raw):
            x = MX - 0.2 - (count - i) * PITCH + run
            e.location = (x, Y, Z)
            show(e, X0 + 0.2 < x < MX + 0.4)
        # the belt carries each cube to `pick` at beat 0; from there on it is the arm's
        for i, c in enumerate(done):
            x = pick - (i + 1 - beat) * PITCH
            c.location = (x, Y, Z + CUBE / 2)
            show(c, x > MX - 0.3)

        # arm: take (0–0.12), carry (to 0.5), leave, come back (to 0.92), wait
        go, back_ = ease(span(beat, 0.1, 0.48)), ease(span(beat, 0.58, 0.94))
        k = go - back_
        yaw = math.pi * (1 - k)                                   # 180° faces the belt, 0° the stack
        r_pick, r_place = ax - pick, sx - ax
        r = r_pick + (r_place - r_pick) * k
        z_pick, z_place = Z + CUBE + 0.4, place + CUBE + 0.4
        lift = 0.28 * math.sin(math.pi * k) if 0 < k < 1 else 0
        z = z_pick + (z_place - z_pick) * k + lift
        turn.rotation_euler = (0, 0, yaw)
        up, fo = reach((0, SH), (r, z), A, B)
        upper.location, upper.rotation_euler = (0, 0, SH), (0, -up, 0)
        fore.location, fore.rotation_euler = (A * math.cos(up), 0, SH + A * math.sin(up)), (0, -fo, 0)
        wrist.location = (r, 0, z)
        carrying = beat < 0.53
        show(held, carrying)
        sink = ease(span(beat, 0.62, 0.95)) * CUBE
        for i, c in enumerate(stack):
            level = LEVELS - i
            zc = 0.53 + level * CUBE + CUBE / 2 - sink
            c.location = (sx, ay, zc)
            show(c, (i > 0 or not carrying) and zc > 0.53 - CUBE * 0.45)

        big.rotation_euler = (math.pi / 2, t * TAU * 6 / 14, 0)
        small.rotation_euler = (math.pi / 2, -t * TAU * 6 / 8, 0)
        for i, b in enumerate(bars):
            b.scale = (1, 1, 0.3 + 0.7 * (0.5 + 0.5 * math.sin(TAU * (t * KINDS - i / 6))))
        st.set_glow(lamp, 0.6 + 5 * bump(beat, 0.2, 0.3))

    return pose
