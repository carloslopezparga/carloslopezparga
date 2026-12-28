"""What the small machines share, those of «At PropHero» and those without a repository: the stand, the lens and a few pieces."""
import math

SIZE = (960, 720)            # shown at 300 px, so 640 is plenty in the file


def stand(st, w=5.6, d=4.0):
    st.box((w, d, 0.26), "slab", (0, 0, -0.26), r=0.12, seg=6, base=True)


def shoot(st, target=(0, 0, 0.95), azimuth=-17):
    st.rig(radius=4.6, target=target, floor=-0.26)
    st.camera(target=target, azimuth=azimuth, elevation=24, distance=26, lens=84, fstop=3.2, focus=(0, -0.3, 1.0))


def tick(st, size, parent=None, loc=(0, 0, 0), material="chalk", r=0.04):
    s = size
    return st.tube([(-0.5 * s, 0, 0.02 * s), (-0.12 * s, 0, -0.36 * s), (0.55 * s, 0, 0.42 * s)], r, material,
                   parent=parent, loc=loc, smooth=False)


def leaf(st, w, h, lines=3, material="chalk", ink="stone", parent=None, loc=(0, 0, 0), rot=(0, 0, 0), thick=0.05):
    """A sheet of paper standing up and facing the front, with some lines written on it."""
    e = st.empty(loc, rot, parent=parent)
    st.box((w, thick, h), material, (0, 0, 0), r=min(0.035, thick * 0.45), seg=3, parent=e)
    for i in range(lines):
        z = h / 2 - h * (i + 1) / (lines + 1)
        long = w * (0.72 if i % 2 == 0 else 0.5)
        st.box((long, 0.02, min(0.08, h * 0.09)), ink, (-(w * 0.72 - long) / 2, -thick / 2 - 0.008, z), r=0.008, seg=1, parent=e)
    return e


def arc(p, q, k, up):
    """From `p` to `q` in a jump `up` high."""
    return tuple(a + (b - a) * k + (up * 4 * k * (1 - k) if i == 2 else 0) for i, (a, b) in enumerate(zip(p, q)))


def deg(x):
    return math.radians(x)


ARROW = [(0, 0), (0, -1.0), (0.235, -0.79), (0.4, -1.16), (0.58, -1.08), (0.42, -0.72), (0.72, -0.72)]


def pointer(st, size, parent=None, loc=(0, 0, 0)):
    """The hand of a person: a mouse pointer with some thickness, its tip at the origin."""
    e = st.empty(loc, parent=parent)
    st.extrude([(x * size, y * size) for x, y in ARROW], 0.12 * size, "graphite", (0, 0, 0), (math.pi / 2, 0, 0), r=0.02 * size, parent=e)
    st.extrude([(x * size * 0.82 + 0.035 * size, y * size * 0.82 - 0.085 * size) for x, y in ARROW], 0.16 * size, "chalk",
               (0, 0, 0), (math.pi / 2, 0, 0), r=0.015 * size, parent=e)
    return e
