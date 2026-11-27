"""Hero: name, rotating tagline and a small neural net running forward passes."""
import random

from svgkit import (BG, CYAN, CYAN_D, DIM, INK, INK2, LINE, ORANGE, SVG, FONTS,
                    card_frame, corner_marks, f)

W, H = 1200, 480

INPUTS = ["Mathematics", "Statistics", "Engineering", "Code"]
OUTPUTS = ["AI", "Automation", "Data"]
# Which inputs feed each output in its forward pass.
ROUTES = {0: [0, 3], 1: [2, 3], 2: [1, 0]}
TAGLINES = [
    "building AI agents & automations",
    "turning manual work into software",
    "statistics × code × engineering",
]

CYCLE = 9.0     # s, three forward passes
HOP = 0.7      # s, one layer to the next


def build() -> SVG:
    s = SVG(W, H, "Carlos López Parga — Industrial Technologies Engineering student at ETSII-UPM. "
                  "Building AI agents and automations.",
            "Banner with Carlos's name and a neural network whose inputs are Mathematics, "
            "Statistics, Engineering and Code, and whose outputs are AI, Automation and Data.")
    rnd = random.Random(7)

    # grid fades in towards the network
    s.defs.append(
        '<radialGradient id="gfade" cx="0.74" cy="0.52" r="0.55">'
        '<stop offset="0" stop-color="#fff" stop-opacity="1"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0.08"/></radialGradient>'
        '<mask id="gmask"><rect width="1200" height="480" fill="url(#gfade)"/></mask>'
        f'<radialGradient id="halo" r="0.5"><stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/>'
        f'<stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="haloO" r="0.5"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".6"/>'
        f'<stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></radialGradient>'
    )
    card_frame(s, grid=True, grid_mask="gmask")

    # ── header strip ──
    s.add(f'<rect x="40" y="31" width="8" height="8" fill="{ORANGE}"/>')
    s.text("carloslopezparga", 58, 40, "mono5", 14, INK2)
    s.text("fig. 01 — forward pass", W - 40, 40, "mono", 14, DIM, anchor="end")
    s.add(f'<path d="M40 60H{W - 40}" stroke="{LINE}"/>')

    # ── name ──
    s.style(
        ".nm{animation:nm .7s cubic-bezier(.2,.7,.2,1) both}"
        "@keyframes nm{from{opacity:0}to{opacity:1}}"
    )
    stagger = lambda i: ("nm", f"animation-delay:{0.15 + i * 0.045:.3f}s")
    s.text("Carlos", 52, 160, "display", 88, INK, glyph_cls=stagger)
    w2 = s.text("López Parga", 52, 248, "display", 88, INK,
                glyph_cls=lambda i: ("nm", f"animation-delay:{0.42 + i * 0.045:.3f}s"))
    s.add(f'<rect x="{f(52 + w2 + 10)}" y="227" width="15" height="15" fill="{ORANGE}"/>')

    s.text("Industrial Technologies Engineering · ETSII-UPM", 54, 300, "sans5", 22, INK2)

    # ── rotating tagline, typed ──
    ty = 358
    s.text(">", 54, ty, "mono5", 22, ORANGE)
    x0 = 82
    s.defs.append(f'<clipPath id="tclip"><rect x="{x0 - 2}" y="{ty - 26}" width="520" height="36"/></clipPath>')
    seg = CYCLE * 4 / 3 / len(TAGLINES)  # 4 s per line
    total = seg * len(TAGLINES)
    css = []
    for i, line in enumerate(TAGLINES):
        n = len(line)
        wpx = FONTS["mono"].width(line, 22)
        a, b = i * seg / total * 100, (i + 1) * seg / total * 100
        typed = a + 1.6 / total * 100
        hold = a + 3.3 / total * 100
        gone = a + 3.8 / total * 100
        # visibility of the line
        css.append(
            f".l{i}{{opacity:{1 if i == 0 else 0};animation:l{i} {total}s linear infinite}}"
            f"@keyframes l{i}{{0%,{a:.2f}%{{opacity:0}}{a + .01:.2f}%,{gone:.2f}%{{opacity:1}}"
            f"{gone + .01:.2f}%,100%{{opacity:0}}}}"
        )
        # cover that slides right (type) then back left (erase)
        css.append(
            f".c{i}{{transform:translateX({wpx + 16:.1f}px);animation:c{i} {total}s infinite}}"
            f"@keyframes c{i}{{0%,{a:.2f}%{{transform:translateX(0);animation-timing-function:steps({n})}}"
            f"{typed:.2f}%,{hold:.2f}%{{transform:translateX({wpx:.1f}px);animation-timing-function:steps({n})}}"
            f"{gone:.2f}%,100%{{transform:translateX(0)}}}}"
        )
        s.add(f'<g class="l{i}" clip-path="url(#tclip)">')
        s.text(line, x0, ty, "mono", 22, CYAN)
        s.add(f'<rect class="c{i}" x="{x0 - 1}" y="{ty - 24}" width="{wpx + 30:.1f}" height="34" fill="{BG}"/>'
              f'<rect class="c{i}" x="{x0 + 1}" y="{ty - 20}" width="11" height="25" fill="{CYAN}" opacity=".85"/>'
              "</g>")
    s.style("".join(css))

    # chips
    cx = 54
    for label in ["Tech Ops Intern @ PropHero", "Intelligent Systems", "Madrid, ES"]:
        cx += s.chip(label, cx, 398, 14, INK2) + 10

    # ── neural net ──
    layers_x = [752, 856, 960, 1048]
    sizes = [4, 6, 6, 3]
    gaps = [66, 50, 50, 84]
    cy = 262
    nodes = [[(lx, cy + (j - (n - 1) / 2) * g) for j in range(n)]
             for lx, n, g in zip(layers_x, sizes, gaps)]

    def edge(p, q):
        dx = (q[0] - p[0]) * 0.5
        return f"M{f(p[0])} {f(p[1])}C{f(p[0] + dx)} {f(p[1])} {f(q[0] - dx)} {f(q[1])} {f(q[0])} {f(q[1])}"

    # base edges with random weights
    base = []
    for L in range(3):
        for p in nodes[L]:
            for q in nodes[L + 1]:
                wgt = rnd.random()
                col = CYAN if wgt > 0.6 else "#22313F"
                op = 0.08 + 0.25 * wgt if wgt > 0.6 else 0.75
                base.append(f'<path d="{edge(p, q)}" stroke="{col}" stroke-opacity="{op:.2f}" '
                            f'stroke-width="{0.7 + wgt * 0.6:.2f}" fill="none"/>')
    s.add("<g>" + "".join(base) + "</g>")

    # forward passes
    pct = lambda t: t / CYCLE * 100
    hop = pct(HOP)
    s.style(
        f".p{{stroke-dasharray:24 130;stroke-dashoffset:24;opacity:0;"
        f"animation:p {CYCLE}s cubic-bezier(.45,0,.55,1) infinite}}"
        f"@keyframes p{{0%{{stroke-dashoffset:24;opacity:1}}{hop:.2f}%{{stroke-dashoffset:-100;opacity:1}}"
        f"{hop + .05:.2f}%,100%{{stroke-dashoffset:-100;opacity:0}}}}"
        f".tr{{opacity:0;animation:tr {CYCLE}s ease-out infinite}}"
        f"@keyframes tr{{0%{{opacity:0}}{pct(HOP * .6):.2f}%{{opacity:.55}}{pct(2.4 - 0):.2f}%{{opacity:.35}}"
        f"{pct(2.9):.2f}%,100%{{opacity:0}}}}"
        f".h{{opacity:0;animation:h {CYCLE}s ease-out infinite}}"
        f"@keyframes h{{0%{{opacity:0}}{pct(.12):.2f}%{{opacity:1}}{pct(.9):.2f}%,100%{{opacity:0}}}}"
        f".ho{{opacity:0;animation:ho {CYCLE}s ease-out infinite}}"
        f"@keyframes ho{{0%{{opacity:0}}{pct(.15):.2f}%{{opacity:1}}{pct(1.0):.2f}%{{opacity:1}}"
        f"{pct(1.5):.2f}%,100%{{opacity:0}}}}"
    )
    pulses, halos, traces = [], [], []
    lit_inputs: dict[int, list[float]] = {}
    for pas in range(3):
        t0 = pas * CYCLE / 3
        act = [ROUTES[pas],
               sorted(rnd.sample(range(6), 3)),
               sorted(rnd.sample(range(6), 3)),
               [pas]]
        for j in act[0]:
            lit_inputs.setdefault(j, []).append(t0)
            px, py = nodes[0][j]
            halos.append(f'<circle class="h" style="animation-delay:{t0:.2f}s" cx="{px}" cy="{f(py)}" r="18" fill="url(#halo)"/>')
        for L in range(3):
            for a in act[L]:
                for b in act[L + 1]:
                    d = t0 + L * HOP + rnd.uniform(0, 0.06)
                    col = ORANGE if L == 2 else CYAN
                    e = edge(nodes[L][a], nodes[L + 1][b])
                    traces.append(f'<path class="tr" style="animation-delay:{d:.2f}s" d="{e}" stroke="{col}" '
                                  f'stroke-width="1.4" fill="none"/>')
                    pulses.append(f'<path class="p" style="animation-delay:{d:.2f}s" d="{e}" pathLength="100" '
                                  f'stroke="{col}" stroke-width="6" stroke-opacity=".18" stroke-linecap="round" fill="none"/>'
                                  f'<path class="p" style="animation-delay:{d:.2f}s" d="{e}" pathLength="100" '
                                  f'stroke="{col}" stroke-width="2.4" stroke-linecap="round" fill="none"/>')
            for b in act[L + 1]:
                qx, qy = nodes[L + 1][b]
                t = t0 + (L + 1) * HOP
                if L == 2:
                    halos.append(f'<circle class="ho" style="animation-delay:{t:.2f}s" cx="{qx}" cy="{f(qy)}" r="30" fill="url(#haloO)"/>')
                else:
                    halos.append(f'<circle class="h" style="animation-delay:{t:.2f}s" cx="{qx}" cy="{f(qy)}" r="18" fill="url(#halo)"/>')
    s.add("<g>" + "".join(traces) + "</g>")
    s.add("<g>" + "".join(halos) + "</g>")
    s.add("<g>" + "".join(pulses) + "</g>")

    # nodes
    nd = []
    for L, layer in enumerate(nodes):
        for (x, y) in layer:
            if L == 3:
                nd.append(f'<circle cx="{x}" cy="{f(y)}" r="7.5" fill="{BG}" stroke="{ORANGE}" stroke-width="2"/>')
            elif L == 0:
                nd.append(f'<circle cx="{x}" cy="{f(y)}" r="6.5" fill="{BG}" stroke="{CYAN}" stroke-width="2"/>')
            else:
                nd.append(f'<circle cx="{x}" cy="{f(y)}" r="5" fill="{BG}" stroke="{CYAN}" stroke-opacity=".8" stroke-width="1.6"/>')
    s.add("".join(nd))

    # labels
    for j, name in enumerate(INPUTS):
        x, y = nodes[0][j]
        s.text(name, x - 16, y + 5, "mono", 14, INK2, anchor="end")
    s.style(f".ol{{opacity:0;animation:ho {CYCLE}s ease-out infinite}}")
    for j, name in enumerate(OUTPUTS):
        x, y = nodes[3][j]
        s.text(name, x + 17, y + 5, "mono5", 15, INK2)
        t = j * CYCLE / 3 + 3 * HOP
        s.text(name, x + 17, y + 5, "mono5", 15, ORANGE, cls="ol", attrs=f' style="animation-delay:{t:.2f}s"')

    # axis labels under the net
    s.text("input", layers_x[0], 432, "mono", 12, DIM, anchor="middle")
    s.text("hidden", (layers_x[1] + layers_x[2]) / 2, 432, "mono", 12, DIM, anchor="middle")
    s.text("output", layers_x[3], 432, "mono", 12, DIM, anchor="middle")
    s.add(f'<path d="M{layers_x[1] - 8} 420H{layers_x[2] + 8}" stroke="{LINE}"/>')
    corner_marks(s, 616, 84, 552, 364, 12, "#2A3B4D")
    return s
