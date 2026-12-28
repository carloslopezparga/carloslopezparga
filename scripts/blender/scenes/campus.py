"""Hero, alternative C: the workshop. Every project's machine at work on its own island, all at once."""
from scenes import forge, kiln, network, racks, slices, sorter

SIZE = (1600, 900)
FRAMES = 72


def build(st):
    poses = []
    k = 0.5
    for module, x, y, turn in ((racks, -6.1, 3.5, -14), (sorter, 0.0, 3.7, -14), (forge, 6.1, 3.5, 0),
                               (kiln, -6.0, -1.2, 0), (slices, 0.1, -1.0, 40), (network, 6.0, -1.2, -10)):
        poses.append(st.place(module, (x, y, 0), k * (0.86 if module is slices else 1.0), turn))
    st.box((17.6, 2.3, 0.3), "slab", (0, -5.5, -0.3), r=0.14, seg=6, base=True)
    st.text("CARLOS LÓPEZ PARGA", size=2.5, depth=0.56, material="letters", loc=(-0.3, -5.45, 0.02), r=0.022)
    st.box((0.36, 0.54, 0.36), "orange", (7.62, -5.45, 0.0), r=0.03, base=True)
    st.rig(radius=10, target=(0, -1, 0.8), floor=-0.3)
    st.camera(target=(0, -0.9, 0.6), azimuth=-9, elevation=36, distance=44, lens=80, fstop=2.8, focus=(0, -3.4, 0.6))

    def pose(t):
        for p in poses:
            p(t)

    return pose
