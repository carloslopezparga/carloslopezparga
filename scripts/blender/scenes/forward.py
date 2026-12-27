"""Hero, alternative B: the forward pass. The network of the portfolio as a desk instrument, with the name in front."""
from scenes import network

SIZE = (1600, 700)
FRAMES = 60


def build(st):
    st.box((13.6, 6.0, 0.3), "slab", (0, -0.5, -0.3), r=0.14, seg=6, base=True)
    pose = network.instrument(st, (0, 0.95, 0), 1.18)
    st.text("CARLOS LÓPEZ PARGA", size=1.96, depth=0.46, material="letters", loc=(-0.25, -2.35, 0.02), r=0.02)
    st.box((0.3, 0.44, 0.3), "orange", (5.98, -2.35, 0), r=0.03, base=True)
    st.rig(radius=8, target=(0, 0, 1.6), floor=-0.3)
    st.camera(target=(0, 0, 1.6), azimuth=-13, elevation=19, distance=38, lens=80, fstop=2.8, focus=(0, -1.8, 1.0))
    return pose
