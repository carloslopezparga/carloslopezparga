"""Portfolio: the forward pass. A small network built like a desk instrument; a pulse crosses it layer by layer.
Same topology as the site's own hero: 4 inputs, two hidden layers of 5, 3 outputs, every layer fully connected."""
import math
import random

from studio import TAU, bump, ease

SIZE = (1600, 800)
FRAMES = 60
LAYERS = (4, 5, 5, 3)
XS = (-3.3, -1.15, 1.15, 3.3)


def instrument(st, loc=(0, 0, 0), k=1.0):
    """Builds the network and returns its pose; also used by the hero that has it as its subject."""
    rnd = random.Random(5)
    root = st.empty(loc)
    root.scale = (k, k, k)
    st.box((8.3, 1.5, 0.34), "bone", (0, 0, 0), r=0.09, base=True, parent=root)
    st.box((7.9, 1.12, 0.05), "graphite", (0, 0, 0.32), r=0.02, base=True, parent=root)
    nodes, cores = [], []
    for li, (n, x) in enumerate(zip(LAYERS, XS)):
        ring = []
        for i in range(n):
            f = i - (n - 1) / 2
            z = 2.25 + f * 0.82
            y = 0.42 * math.cos(f * 0.62) - 0.3 if li in (1, 2) else 0.12 * math.cos(f)
            ring.append((x, y, z))
        nodes.append(ring)
        st.cyl(0.05, ring[-1][2] - 0.3, "steel", (x, 0.12, 0.34), r=0.01, n=24, base=True, parent=root)
        st.cyl(0.2, 0.08, "slate", (x, 0.12, 0.34), r=0.02, n=48, base=True, parent=root)
        st.torus(0.05, 0.02, "steel", (x, 0.12, ring[-1][2]), parent=root)
        for i, p in enumerate(ring):
            color = "#FF6A2B" if li == 3 else "#3FD0E0"
            m = st.glow(color, 0.2, key=f"n{li}{i}")
            r = 0.2 if li != 3 else 0.25
            st.ball(r, m, p, parent=root)
            st.torus(r + 0.075, (0.03, 0.055, 0.012), "bone", p, (0, math.pi / 2, 0), n=64, square=True, parent=root)
            st.tube([(x, 0.12, p[2]), (p[0], p[1], p[2])], 0.02, "steel", parent=root, smooth=False)
            cores.append((m, li, i))
    edges = []
    for li in range(3):
        for a in nodes[li]:
            for b in nodes[li + 1]:
                w = rnd.random()
                st.tube([a, b], 0.008 + 0.016 * w * w, "steel" if w < 0.6 else "brass", parent=root, smooth=False)
                edges.append((li, a, b, w))
    # the pulses: along the heavier connections of each step
    pulses = []
    for li in range(3):
        best = sorted((e for e in edges if e[0] == li), key=lambda e: -e[3])[:9]
        for _, a, b, w in best:
            for trail in range(3):
                m = "cyan" if li < 2 else "orange"
                g = st.glow("#3FD0E0" if li < 2 else "#FF6A2B", 2.2 - trail * 0.6, key=f"p{li}{trail}")
                pulses.append((st.ball(0.085 - trail * 0.018, g, sub=3, parent=root), li, a, b, trail))

    def pose(t):
        for o, li, a, b, trail in pulses:
            u = (t * 4 - li - 0.12 - trail * 0.07) % 4       # layer li fires at quarter li of the loop
            on = 0 < u < 0.86
            o.hide_render = not on
            if on:
                v = ease(u / 0.86)
                o.location = tuple(p + (q - p) * v for p, q in zip(a, b))
        for m, li, i in cores:
            st.set_glow(m, 0.12 + (3.2 if li < 3 else 4.0) * bump(t, (li / 4 + 0.02) % 1, 0.14))

    return pose


def build(st):
    st.box((10.2, 4.4, 0.3), "slab", (0, 0, -0.3), r=0.14, seg=6, base=True)
    pose = instrument(st)
    st.rig(radius=7, target=(0, 0, 1.6), floor=-0.3)
    st.camera(target=(0, 0, 1.8), azimuth=-24, elevation=15, distance=35, lens=90, fstop=3.2, focus=(-0.6, -0.3, 2.0))
    return pose
