"""At PropHero: a spreadsheet per team goes in, one page comes out. What each sheet knows flies to its row; the row that
does not add up stays orange until a person settles it. No row shows a figure: they are all just full, or not yet."""
import math

from mathutils import Euler, Matrix, Quaternion, Vector

from studio import CYAN, ORANGE, back, bump, ease, show, span

SIZE = (1600, 800)
FRAMES = 84
FPS = 16
STILL = 0.66                 # the still frame: eight rows in, one still open, and the pointer on its way
ROWS = 9
ODD = 4                      # the row that needs a person
STEP = 0.318                 # from one row to the next
TILE = (0.47, 0.09, 0.33)
FITS = 0.7                   # a cell gets smaller on its way, to the height of a row
CLICK, CLEAR = 0.72, 0.9     # when it is settled, and when everything starts again


def matrix(loc, rot):
    return Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4()


def tile(st):
    """Orange on one side, cyan on the other."""
    e = st.empty()
    w, d, h = TILE
    st.box((w, d / 2, h), "orange", (0, -d / 4, 0), r=0.02, seg=3, parent=e)
    st.box((w, d / 2, h), "cyan", (0, d / 4, 0), r=0.02, seg=3, parent=e)
    return e


def sheet(st, loc, turn, header, gone):
    """A spreadsheet on its stand: header, rows of cells and, in `gone`, the holes of the cells that leave."""
    rot = (math.radians(-13), 0, math.radians(turn))
    e = st.empty(loc, rot)
    W, H = 1.86, 2.42
    st.box((W, 0.1, H), "chalk", (0, 0, 0), r=0.04, seg=4, base=True, parent=e)
    st.box((W - 0.16, 0.05, 0.24), header, (0, -0.045, H - 0.34), r=0.02, seg=3, base=True, parent=e)
    def cell(r, c):
        return (c - 1) * 0.575, H - 0.68 - r * 0.455

    for r in range(4):
        for c in range(3):
            x, z = cell(r, c)
            if (r, c) in gone:
                st.box((TILE[0], 0.03, TILE[2]), "slate", (x, -0.04, z), r=0.012, seg=2, parent=e)
            else:
                st.box((TILE[0], 0.045, TILE[2]), "stone", (x, -0.045, z), r=0.02, seg=2, parent=e)
    st.box((1.1, 0.5, 0.1), "slate", (loc[0], loc[1] + 0.08, 0), (0, 0, math.radians(turn)), r=0.03, base=True)
    world = matrix(loc, rot)
    return [world @ Matrix.Translation((cell(r, c)[0], -0.1, cell(r, c)[1])) for r, c in gone]


def build(st):
    st.box((10.8, 4.1, 0.3), "slab", (0, 0.05, -0.3), r=0.14, seg=6, base=True)

    # a spreadsheet per team, each its own way
    starts = []
    starts += sheet(st, (-4.2, 0.95, 0.08), 13, "slate", [(1, 1), (3, 0), (2, 2)])
    starts += sheet(st, (-2.72, 0.1, 0.08), -3, "stone", [(0, 1), (2, 0), (3, 2)])
    starts += sheet(st, (-1.3, -0.95, 0.08), -15, "graphite", [(0, 1), (2, 2), (1, 0)])
    order = [0, 3, 6, 1, 4, 7, 2, 5, 8]            # no sheet sends two in a row

    # one page
    P, PR = (2.8, 0.4, 0.16), (math.radians(-9), 0, math.radians(-13))
    page = st.empty(P, PR)
    W, H = 4.5, 3.72
    st.box((W, 0.2, H), "bone", (0, 0, 0), r=0.09, seg=6, base=True, parent=page)
    st.box((W - 0.26, 0.08, H - 0.26), "graphite", (0, -0.075, 0.13), r=0.05, seg=4, base=True, parent=page)
    st.box((1.5, 0.05, 0.13), "chalk", (-W / 2 + 1.06, -0.11, H - 0.43), r=0.02, seg=2, base=True, parent=page)
    st.box((0.52, 0.03, 0.13), "slate", (W / 2 - 0.57, -0.11, H - 0.43), r=0.012, seg=2, base=True, parent=page)
    lamp = st.box((0.52, 0.05, 0.13), st.glow(CYAN, 1.4), (W / 2 - 0.57, -0.115, H - 0.43), r=0.02, seg=2, base=True, parent=page)
    st.box((2.6, 0.9, 0.16), "slate", (P[0], P[1] + 0.1, 0), (0, 0, PR[2]), r=0.05, base=True)
    ends, fills, world = [], [], matrix(P, PR)
    for i in range(ROWS):
        z = H - 0.72 - i * STEP
        st.box((W - 0.5, 0.03, STEP - 0.065), "rubber", (0, -0.11, z), r=0.012, seg=2, parent=page)
        st.box((0.86, 0.03, 0.075), "stone", (-0.98, -0.13, z), r=0.012, seg=2, parent=page)
        L = 2.1
        st.box((L, 0.03, 0.12), "slate", (0.86, -0.13, z), r=0.014, seg=2, parent=page)
        pair = []
        for m in (st.glow(CYAN, 0.7), st.glow(ORANGE, 1.2)):
            pivot = st.empty((0.86 - L / 2, -0.15, z), parent=page)
            st.box((L, 0.05, 0.12), m, (L / 2, 0, 0), r=0.02, seg=2, parent=pivot)
            pair.append(pivot)
        fills.append(pair)
        ends.append(world @ Matrix.Translation((-1.76, -0.17, z)))
    tiles = [tile(st) for _ in range(ROWS)]

    # the person
    arrow = [(0, 0), (0, -1.0), (0.235, -0.79), (0.4, -1.16), (0.58, -1.08), (0.42, -0.72), (0.72, -0.72)]
    hand = st.empty(parent=page)
    st.extrude([(x * 0.86, y * 0.86) for x, y in arrow], 0.13, "chalk", (0, 0, 0), (math.pi / 2, 0, 0), r=0.02, parent=hand)
    odd_z = H - 0.72 - ODD * STEP

    st.rig(radius=7, target=(0, 0, 1.35), floor=-0.3)
    st.camera(target=(0, 0, 1.35), azimuth=-13, elevation=21, distance=35, lens=86, fstop=3.4, focus=(0.4, -0.3, 1.5))

    def pose(t):
        leave = ease(span(t, CLEAR, 0.965))         # the page empties…
        fresh = back(span(t, 0.94, 0.995), 0.9)     # …and the sheets are full again
        settle = ease(span(t, CLICK, CLICK + 0.05))
        for i, src in enumerate(order):
            a = 0.03 + i * 0.052
            k = span(t, a, a + 0.2)
            e, A, B = tiles[i], starts[src], ends[i]
            p, q = A.to_translation(), B.to_translation()
            out = A.to_quaternion() @ Vector((0, -1, 0))
            into = B.to_quaternion() @ Vector((0, -1, 0))
            c1 = p + out * 0.9 + Vector((0.35, 0, 1.15))
            c2 = q + into * 1.7 + Vector((-0.8, 0, 0.55))
            u = ease(k)
            e.rotation_mode = "QUATERNION"
            if t > 0.94:                            # back in its sheet, for the next lap
                e.location, e.rotation_quaternion = p, A.to_quaternion()
                e.scale = (max(0.01, fresh),) * 3
                show(e, fresh > 0.02)
            else:
                e.location = p * (1 - u) ** 3 + c1 * 3 * u * (1 - u) ** 2 + c2 * 3 * u * u * (1 - u) + q * u ** 3
                turn = A.to_quaternion().slerp(B.to_quaternion(), u)
                flip = settle if i == ODD else ease(span(k, 0.55, 0.98))
                e.rotation_quaternion = turn @ Quaternion((0, 0, 1), math.pi * flip)
                k = 1 - (1 - FITS) * ease(span(u, 0.5, 1.0))
                e.scale = (k * (1 - leave), 1, k * (1 - leave))
                show(e, leave < 0.98)
            grow = ease(span(t, a + 0.18, a + 0.29)) * (1 - leave)
            cy, og = fills[i]
            if i == ODD:
                og.scale = (max(0.01, 0.42 * grow), 1, 1)
                show(og, grow > 0.02 and settle < 0.5)
                cy.scale = (max(0.01, (0.42 + 0.58 * ease(span(t, CLICK + 0.02, CLICK + 0.11))) * grow), 1, 1)
                show(cy, grow > 0.02 and settle >= 0.5)
            else:
                cy.scale = (max(0.01, grow), 1, 1)
                show(cy, grow > 0.02)
                show(og, False)
        # the pointer waits by the edge, goes to the open row, presses it and goes back
        go = ease(span(t, 0.5, 0.67)) * (1 - ease(span(t, 0.8, 0.93)))
        press = bump(t, CLICK, 0.035)
        rest, there = Vector((1.2, -0.42, 1.24)), Vector((0.1, -0.36, odd_z + 0.02))
        at = rest.lerp(there, go)
        hand.location = (at.x, at.y + 0.13 * press, at.z)
        hand.scale = (1 - 0.1 * press,) * 3
        show(lamp, settle > 0.5 and leave < 0.5)

    return pose
