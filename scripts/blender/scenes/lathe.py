"""A part in 316L steel: the bar turns, the tool takes off what is not needed in four phases, and what is left is the part."""
import math

from scenes._small import arc, deg, shoot, stand
from studio import CYAN, TAU, back, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.4
RAW, FACE = 0.46, -1.0                                           # radius of the bar, and where the chuck ends
STEPS = ((0.20, 0.5), (0.36, 0.75), (0.27, 0.65), (0.4, 0.6))   # radius and length of each phase, from the free end


def build(st):
    stand(st, 5.8, 2.9)
    z = 1.15
    # the bed and its two rails
    st.box((4.9, 1.15, 0.34), "slate", (0.05, 0, 0), r=0.06, base=True)
    for y in (-0.42, 0.42):
        st.box((4.4, 0.12, 0.1), "steel", (0.25, y, 0.33), r=0.02, base=True)
    # the head, with a lamp per phase
    st.box((1.15, 1.3, 1.62), "bone", (-1.9, 0, 0.2), r=0.1, seg=5, base=True)
    st.box((1.2, 1.36, 0.12), "slate", (-1.9, 0, 0.2), r=0.04, base=True)
    st.box((0.92, 0.05, 0.3), "graphite", (-1.9, -0.645, 1.36), r=0.05, base=True)
    lamps = [(st.ball(0.075, "slate", (-2.22 + i * 0.215, -0.67, 1.51), sub=3), st.ball(0.08, st.glow(CYAN, 1.8), (-2.22 + i * 0.215, -0.675, 1.51), sub=3))
             for i in range(4)]
    spin = st.empty((-1.0, 0, z))
    st.cyl(0.66, 0.34, "steel", (-0.17, 0, 0), (0, math.pi / 2, 0), r=0.05, n=96, parent=spin)
    st.torus(0.56, (0.02, 0.012, 0.005), "graphite", (0.005, 0, 0), (0, math.pi / 2, 0), square=True, parent=spin)
    jaws = []
    for i in range(3):
        a = st.empty((0, 0, 0), (TAU * i / 3, 0, 0), parent=spin)
        jaws.append(st.box((0.22, 0.2, 0.26), "graphite", (0.1, 0, 0.56), r=0.03, parent=a))
    # the part: the bar that is left to turn, in orange, and what is already done, in cyan
    work = st.empty((FACE, 0, z))
    total = sum(long for _, long in STEPS)
    x, done = total, []
    for radius, long in STEPS:
        x -= long
        done.append((st.cyl(radius, long, "cyan", (x + long / 2, 0, 0), (0, math.pi / 2, 0), r=0.025, n=96, parent=work), x, long))
    raw = st.empty((0, 0, 0), parent=work)
    st.cyl(RAW, 1.0, "orange", (0.5, 0, 0), (0, math.pi / 2, 0), r=0.012, n=96, parent=raw)
    # the tool, on its carriage
    car = st.empty()
    st.box((0.62, 1.3, 0.2), "bone", (0.1, 0, 0.42), r=0.05, base=True, parent=car)
    slide = st.empty(parent=car)
    st.box((0.44, 0.5, 0.42), "graphite", (0.1, -0.35, 0.62), r=0.05, base=True, parent=slide)
    st.box((0.14, 0.62, 0.14), "steel", (0.03, 0.05, z - 0.07), r=0.02, base=True, parent=slide)
    st.box((0.15, 0.1, 0.15), "brass", (0.03, 0.36, z - 0.075), (0, 0, deg(45)), r=0.012, base=True, parent=slide)
    st.box((0.18, 0.26, 0.32), "graphite", (0.1, -0.35, 1.02), r=0.04, base=True, parent=slide)
    wheel = st.empty((0.1, -0.72, 0.52), parent=car)
    st.torus(0.17, 0.03, "steel", (0, 0, 0), (math.pi / 2, 0, 0), n=48, parent=wheel)
    st.box((0.3, 0.04, 0.04), "steel", (0, 0, 0), r=0.01, parent=wheel)
    # the point that holds the free end
    st.box((0.62, 0.8, 0.86), "bone", (2.35, 0, 0.42), r=0.08, base=True)
    point = st.empty((1.5, 0, z))
    st.cyl(0.13, 0.22, "steel", (0.1, 0, 0), (0, -math.pi / 2, 0), r=0, r2=0.02, n=48, parent=point)
    st.cyl(0.13, 0.4, "steel", (0.4, 0, 0), (0, math.pi / 2, 0), r=0.01, n=48, parent=point)
    # what comes off
    chips = [st.torus(0.085, 0.022, "orange", n=24, m=8, arc=TAU * 0.72) for _ in range(9)]
    # and where the part ends up
    st.box((2.75, 0.62, 0.12), "slate", (0.35, -1.1, 0), r=0.04, base=True)
    st.box((2.6, 0.46, 0.03), "graphite", (0.35, -1.1, 0.11), r=0.02, base=True)
    tray = (0.35 - total / 2, -1.1, 0.56)
    kept = st.empty((0.35, -1.1, 0.14))
    x = total
    for radius, long in STEPS:
        x -= long
        st.cyl(radius, long, "cyan", (x + long / 2 - total / 2, 0, 0.42), (0, math.pi / 2, 0), r=0.025, n=96, parent=kept)
    shoot(st, (0, 0, 0.95))

    marks = [0.1]                                        # when each phase begins, by its length
    for _, long in STEPS:
        marks.append(marks[-1] + 0.52 * long / total)

    def pose(t):
        spin.rotation_euler = (-TAU * 2 * ease(span(t, 0.02, 0.72)), 0, 0)
        phase = next((i for i in range(4) if t < marks[i + 1]), 3)
        cut = sum(long * span(t, marks[i], marks[i + 1]) for i, (_, long) in enumerate(STEPS))
        left = total - cut
        out = ease(span(t, 0.65, 0.72))                              # the tool goes back, the part is let go
        fresh = back(span(t, 0.88, 0.985), 0.8)                      # and another bar comes in
        raw.scale = (max(0.001, total * fresh if t > 0.87 else left), 1, 1)
        show(raw, fresh > 0.01 if t > 0.87 else left > 0.004)
        go = ease(span(t, 0.75, 0.87))
        work.location = arc((FACE, 0, z), tray, go, 0.4) if t < 0.87 else (FACE, 0, z)
        for o, x, long in done:
            show(o, left <= x + long - 0.02 and t < 0.87)
        leave = 1 - ease(span(t, 0.92, 0.99))
        kept.scale = (max(0.01, leave),) * 3
        for o in kept.children:
            show(o, t >= 0.87 and leave > 0.02)
        for i, (_, on) in enumerate(lamps):
            show(on, marks[i + 1] - 0.01 < t < 0.93)
        car.location = (FACE + (total if t > 0.87 else left), 0, 0)
        if 0.72 < t < 0.87:
            car.location = (FACE + total * ease(span(t, 0.74, 0.86)), 0, 0)
        inn = ease(span(t, 0.04, 0.1)) * (1 - out)
        depth = STEPS[phase][0] + (STEPS[0][0] - STEPS[3][0]) * ease(span(t, 0.74, 0.86))      # back to the first phase
        slide.location = (0, -depth - 0.42 - (1 - inn) * 0.3, 0)
        wheel.rotation_euler = (0, -TAU * 2 * (car.location.x - FACE) / total, 0)
        point.location = (1.5 + 0.28 * (ease(span(t, 0.7, 0.75)) - ease(span(t, 0.93, 0.99))), 0, z)
        grip = ease(span(t, 0.7, 0.75)) - ease(span(t, 0.93, 0.99))
        for j in jaws:
            j.location = (0.1, 0, 0.56 + 0.1 * grip)
        for i, o in enumerate(chips):
            a = 0.12 + i * 0.058
            k = span(t, a, a + 0.13)
            x0 = FACE + total * (1 - span(a, 0.1, 0.62))
            o.location = (x0 + 0.25 * k + 0.05 * (i % 3), -0.5 - 0.75 * k, z + 0.1 + 0.44 * math.sin(math.pi * k) - 0.95 * k * k)
            o.rotation_euler = (5 * k + i, 7 * k, i * 1.3)
            show(o, 0 < k < 1)

    return pose
