"""Partner pipeline: how many contacts are in each stage, where they are, and which one has no next step."""
import math

from scenes._small import deg, shoot, stand
from studio import CYAN, ORANGE, TAU, back, bump, ease, show, span

SIZE = (960, 720)
WIDTH = 640
FRAMES = 60
FPS = 14
STILL = 0.3
RINGS = ((1.2, 2.75), (0.9, 2.1), (0.62, 1.45), (0.36, 0.85))      # radius and height of each stage
BEADS = 12
X, Y = -1.15, 0.2


def build(st):
    stand(st, 5.6, 3.5)
    for n, (r, z) in enumerate(RINGS):
        st.torus(r, (0.05, 0.11, 0.025), "bone", (X, Y, z), square=True)
        st.torus(r + 0.052, (0.012, 0.05, 0.005), "slate", (X, Y, z), square=True)
    for a in (35, 155, 275):
        c, s = math.cos(deg(a)), math.sin(deg(a))
        st.tube([(X + (r + 0.07) * c, Y + (r + 0.07) * s, z) for r, z in RINGS] + [(X + 0.75 * c, Y + 0.75 * s, 0.05)],
                0.035, "steel", smooth=False)
    st.cyl(0.95, 0.12, "slate", (X, Y, 0), r=0.04, n=96, base=True)
    st.torus(0.7, (0.05, 0.06, 0.02), "bone", (X, Y, 0.16), square=True)
    # what comes out stays in the dish
    for i in range(7):
        a, r = TAU * i / 6, 0.0 if i == 6 else 0.38
        st.ball(0.15, "cyan", (X + r * math.cos(a), Y + r * math.sin(a), 0.25), sub=3)
    beads = [[st.ball(0.13, m, sub=3) for m in ("orange", "cyan")] for _ in range(BEADS)]
    # the map: some areas taller than others, and a pin in each one that has contacts
    m = st.empty((1.5, 0.1, 0.0), (0, 0, deg(-6)))
    st.box((2.3, 2.3, 0.14), "slab2", (0, 0, 0), r=0.05, seg=4, base=True, parent=m)
    blocks = ((-0.72, 0.62, 0.7, 0.86, 0.16), (0.12, 0.7, 0.78, 0.7, 0.26), (0.8, 0.5, 0.46, 1.1, 0.12), (-0.8, -0.3, 0.54, 0.76, 0.24),
              (-0.08, -0.12, 0.72, 0.72, 0.4), (-0.42, -0.86, 1.1, 0.42, 0.14), (0.64, -0.62, 0.78, 0.86, 0.2))
    for x, y, w, d, h in blocks:
        st.box((w, d, h), "stone" if h < 0.3 else "slate", (x, y, 0.12), r=0.035, base=True, parent=m)
    pins = []
    for n, (x, y, h) in enumerate(((-0.72, 0.62, 0.28), (0.12, 0.72, 0.38), (-0.08, -0.12, 0.52), (0.64, -0.62, 0.32))):
        e = st.empty((x, y, h), parent=m)
        lost = n == 3
        st.cyl(0.02, 0.5, "steel", (0, 0, 0.25), r=0.004, n=24, r2=0.035, parent=e)
        st.ball(0.17, "orange" if lost else "cyan", (0, 0, 0.62), sub=4, parent=e)
        halo = st.torus(0.25, 0.022, st.glow(ORANGE if lost else CYAN, 1.8), (0, 0, 0.03), parent=e)
        pins.append((e, halo, lost))
    shoot(st, (0, 0, 1.2), -14)

    def path(k):
        """Down the funnel: round each ring once, and on to the next. `k` goes from 0 to 1."""
        u = k * len(RINGS)
        n = min(int(u), len(RINGS) - 1)
        f = u - n
        r0, z0 = RINGS[n]
        r1, z1 = RINGS[n + 1] if n + 1 < len(RINGS) else (0.05, 0.3)
        drop = ease(span(f, 0.62, 1.0))
        r = (r0 - 0.2) + ((max(r1 - 0.2, 0.02)) - (r0 - 0.2)) * drop
        z = z0 + 0.02 + (z1 - z0) * drop * drop
        return r, z

    def pose(t):
        for i, pair in enumerate(beads):
            k = (i + t) / BEADS
            r, z = path(k)
            a = TAU * (k * 3 + 0.1)
            new = ease(span(k, 0.0, 0.05))
            end = 1 - ease(span(k, 0.965, 1.0))
            for j, b in enumerate(pair):
                b.location = (X + r * math.cos(a), Y + r * math.sin(a), z + 0.5 * (1 - new))
                b.scale = (max(0.01, new * (0.3 + 0.7 * end)),) * 3
                show(b, (k > 0.75) == (j == 1))
        for n, (e, halo, lost) in enumerate(pins):
            beat = bump(t, 0.15 + n * 0.2, 0.09)
            e.scale = (1, 1, 1 + 0.16 * beat)
            grow = span(t, 0.15 + n * 0.2, 0.33 + n * 0.2) if not lost else (t * 2) % 1.0
            halo.scale = (0.5 + 1.1 * grow, 0.5 + 1.1 * grow, 1)
            show(halo, 0.02 < grow < 0.9)

    return pose
