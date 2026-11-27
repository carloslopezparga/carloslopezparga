"""Project tiles: an animated diagram of what each project does, plus title, blurb and stack."""
import math
import random

from svgkit import (BG, CYAN, CYAN_D, DIM, GRID, INK, INK2, LINE, ORANGE, ORANGE_D, PANEL,
                    SVG, arrow, card_frame, f)

W, H = 600, 440
VIS_H = 236


def _tile(title_alt: str, kicker: str, note: str, title: str, blurb: str, tags: list[str]) -> SVG:
    s = SVG(W, H, title_alt)
    card_frame(s, rx=12, grid=False)
    pid = s.uid("pd")
    s.defs.append(f'<pattern id="{pid}" width="20" height="20" patternUnits="userSpaceOnUse">'
                  f'<circle cx="10" cy="10" r="1" fill="{GRID}"/></pattern>'
                  f'<clipPath id="vis"><rect x="1" y="1" width="{W - 2}" height="{VIS_H}" rx="11"/></clipPath>')
    s.add(f'<rect x="1" y="1" width="{W - 2}" height="{VIS_H}" rx="11" fill="url(#{pid})"/>'
          f'<path d="M1 {VIS_H}H{W - 1}" stroke="{LINE}"/>')
    s.text(kicker, 28, 38, "mono", 14, DIM)
    s.text(note, W - 50, 38, "mono5", 14, INK2, anchor="end")
    arrow(s, W - 40, 27, 12, INK2, "ne", 1.8)

    s.text(title, 28, 290, "display", 38, INK)
    s.paragraph(blurb, 28, 326, W - 56, "sans", 18, 1.42, INK2)
    x = 28
    for t in tags:
        x += s.chip(t, x, 392, 14, INK2, h=28) + 8
    return s


def _moving_dot(s: SVG, cls: str, waypoints, dur: float, delay: float, r: float = 3.5,
                color: str = CYAN) -> None:
    """A dot that follows straight segments between (t%, x, y, opacity) waypoints."""
    x0, y0 = waypoints[0][1], waypoints[0][2]
    frames = "".join(f"{t}%{{transform:translate({f(x - x0)}px,{f(y - y0)}px);opacity:{o}}}"
                     for t, x, y, o in waypoints)
    s.style(f".{cls}{{opacity:0;animation:{cls} {dur}s linear {delay:.2f}s infinite}}@keyframes {cls}{{{frames}}}")
    s.add(f'<circle class="{cls}" cx="{f(x0)}" cy="{f(y0)}" r="{r}" fill="{color}"/>')


def jobhunt() -> SVG:
    s = _tile("job-hunt-copilot: a Python CLI and Telegram bot that pulls internships from the public "
              "Greenhouse, Lever and Ashby job boards, scores each one against my profile and drafts a "
              "tailored CV, cover letter and LinkedIn note. It never applies on its own.",
              "python cli · telegram bot", "repo", "job-hunt-copilot",
              "Finds internships on Greenhouse, Lever and Ashby, scores each one against my profile "
              "and drafts the application. It never applies on its own.",
              ["Python", "SQLite", "Jinja2", "pytest", "Telegram"])
    srcs = [(78, "greenhouse"), (124, "lever"), (170, "ashby")]
    for y, lab in srcs:
        s.add(f'<rect x="28" y="{y - 15}" width="112" height="30" rx="4" fill="{PANEL}" stroke="{LINE}"/>')
        s.text(lab, 84, y + 5, "mono", 14, INK2, anchor="middle")
    # funnel
    fx0, fx1, cy = 196, 330, 124
    s.add(f'<path d="M{fx0} {cy - 78}L{fx1} {cy - 16}V{cy + 16}L{fx0} {cy + 78}Z" fill="{CYAN}" fill-opacity=".06" '
          f'stroke="{CYAN}" stroke-opacity=".45"/>')
    s.add(f'<path d="M{(fx0 + fx1) / 2} {cy - 46}V{cy + 46}" stroke="{ORANGE}" stroke-dasharray="3 4"/>')
    s.text("score", (fx0 + fx1) / 2, 222, "mono", 13, DIM, anchor="middle")
    # drafts
    dx, dy = 392, 92
    for k in range(3)[::-1]:
        x, y = dx + k * 9, dy + k * 7
        s.add(f'<rect x="{x}" y="{y}" width="50" height="62" rx="3" fill="{BG}" stroke="{CYAN if k == 0 else LINE}"/>')
    for k in range(4):
        s.add(f'<path d="M{dx + 9} {dy + 15 + k * 11}H{dx + (40 if k < 3 else 28)}" stroke="{INK2}" stroke-opacity=".5" stroke-width="2"/>')
    s.text("drafts", dx + 34, 222, "mono", 13, DIM, anchor="middle")
    # telegram plane
    px, py = 520, 104
    s.add(f'<path d="M{fx1 + 8} {cy}H{dx - 10}" stroke="{LINE}" stroke-dasharray="3 4"/>'
          f'<path d="M{dx + 70} {cy}H{px - 8}" stroke="{LINE}" stroke-dasharray="3 4"/>')
    s.add(f'<path d="M{px} {py + 20}L{px + 50} {py}L{px + 40} {py + 44}L{px + 26} {py + 30}Z" fill="none" '
          f'stroke="{ORANGE}" stroke-width="2" stroke-linejoin="round"/>'
          f'<path d="M{px + 50} {py}L{px + 26} {py + 30}V{py + 40}" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-linejoin="round"/>')
    s.text("telegram", px + 25, 222, "mono", 13, DIM, anchor="middle")
    s.style(".pl{animation:pl 3s ease-in-out infinite}@keyframes pl{50%{transform:translate(3px,-3px)}}")
    # dots through the funnel
    rnd = random.Random(11)
    for i in range(12):
        y0 = srcs[i % 3][0]
        ym = cy + rnd.uniform(-50, 50)
        keep = i % 3 == 1
        if keep:
            wp = [(0, 142, y0, 0), (8, 150, y0, 1), (40, fx0 + 4, ym, 1), (68, fx1, cy + rnd.uniform(-8, 8), 1),
                  (86, dx - 12, cy, 1), (90, dx - 8, cy, 0), (100, dx - 8, cy, 0)]
            col = CYAN
        else:
            mid = (fx0 + fx1) / 2
            wp = [(0, 142, y0, 0), (8, 150, y0, 1), (40, fx0 + 4, ym, 1), (58, mid - 4, ym * .7 + cy * .3, .9),
                  (64, mid + 2, ym * .7 + cy * .3, 0), (100, mid + 2, ym * .7 + cy * .3, 0)]
            col = INK2
        _moving_dot(s, f"j{i}", wp, 4.8, i * 0.4, 3.4, col)
    return s


def oleacarb() -> SVG:
    s = _tile("OLEACARB: team project site for a plant design in Jaén that turns olive pits into hard carbon "
              "for sodium-ion battery anodes, with a live process diagram, a navigable 3D plant and a Monte "
              "Carlo financial simulator. Built with Astro, Svelte, d3 and three.js.",
              "team project · web", "live site", "OLEACARB",
              "Site for our plant design that turns olive pits into hard carbon for sodium-ion batteries: "
              "live process diagram, 3D plant and a Monte Carlo simulator.",
              ["Astro", "Svelte", "d3", "three.js", "Playwright"])
    s.defs.append(f'<linearGradient id="vol" x1="0" y1="1" x2="0.4" y2="0"><stop offset="0" stop-color="{INK2}" stop-opacity=".22"/>'
                  f'<stop offset="1" stop-color="{INK2}" stop-opacity="0"/></linearGradient>'
                  f'<linearGradient id="mainb" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity=".28"/>'
                  f'<stop offset=".55" stop-color="{CYAN}" stop-opacity=".28"/><stop offset="1" stop-color="{ORANGE}" stop-opacity=".5"/></linearGradient>')
    top, hgt = 84, 108
    n1, n2, n3 = 60, 262, 452
    # input band (pits -> carbonization)
    s.add(f'<rect x="{n1 + 10}" y="{top}" width="{n2 - n1 - 10}" height="{hgt}" fill="{CYAN}" fill-opacity=".16"/>')
    # volatiles: upper 84 px leave upwards
    vh, keep = 74, 34
    s.add(f'<path d="M{n2 + 10} {top}C{n2 + 90} {top} {n2 + 110} 62 {n2 + 170} 58L{n2 + 190} 58'
          f'C{n2 + 150} 70 {n2 + 120} {top + vh} {n2 + 10} {top + vh}Z" fill="url(#vol)"/>')
    s.text("volatiles", n2 + 196, 66, "mono", 13, DIM)
    # hard carbon band
    s.add(f'<path d="M{n2 + 10} {top + vh}C{n2 + 100} {top + vh} {n3 - 100} {150 - keep / 2} {n3} {150 - keep / 2}'
          f'V{150 + keep / 2}C{n3 - 100} {150 + keep / 2} {n2 + 100} {top + hgt} {n2 + 10} {top + hgt}Z" fill="url(#mainb)"/>')
    # nodes
    for x, y0, hh, col in [(n1, top, hgt, CYAN), (n2, top, hgt, CYAN), (n3, 150 - keep / 2, keep, ORANGE)]:
        s.add(f'<rect x="{x}" y="{y0}" width="10" height="{hh}" fill="{col}"/>')
    s.text("olive pits", n1 - 2, top + hgt + 26, "mono", 13, INK2)
    s.text("carbonization", n2 + 5, top + hgt + 26, "mono", 13, INK2, anchor="middle")
    s.text("hard carbon", n3 + 5, 150 + keep / 2 + 26, "mono", 13, ORANGE, anchor="middle")
    # battery
    bx, by = 512, 134
    s.add(f'<path d="M{n3 + 12} 150H{bx - 6}" stroke="{ORANGE}" stroke-width="2"/>'
          f'<rect x="{bx}" y="{by}" width="52" height="32" rx="4" fill="none" stroke="{INK2}" stroke-width="2"/>'
          f'<rect x="{bx + 52}" y="{by + 10}" width="5" height="12" rx="1" fill="{INK2}"/>')
    s.style(".chg{transform-box:fill-box;transform-origin:left;animation:chg 3.2s ease-in-out infinite}"
            "@keyframes chg{0%{transform:scaleX(.15)}70%,100%{transform:scaleX(1)}}")
    s.add(f'<rect class="chg" x="{bx + 5}" y="{by + 5}" width="42" height="22" rx="2" fill="{ORANGE}" fill-opacity=".75"/>')
    s.text("Na-ion", bx + 26, by + 58, "mono", 13, DIM, anchor="middle")
    # flowing particles along the band centrelines
    s.style(".fl{stroke-dasharray:2 14;animation:fl 1.4s linear infinite}@keyframes fl{to{stroke-dashoffset:-16}}")
    for k in range(4):
        y = top + 14 + k * 26
        s.add(f'<path class="fl" d="M{n1 + 14} {y}H{n2 - 4}" stroke="{CYAN}" stroke-opacity=".7" stroke-width="2" stroke-linecap="round"/>')
    for k in range(2):
        y = top + vh + 10 + k * 16
        ye = 150 - keep / 2 + 10 + k * 16
        s.add(f'<path class="fl" d="M{n2 + 14} {y}C{n2 + 100} {y} {n3 - 100} {ye} {n3 - 4} {ye}" stroke="{ORANGE}" '
              f'stroke-opacity=".8" stroke-width="2" fill="none" stroke-linecap="round"/>')
    for k in range(3):
        y = top + 12 + k * 22
        s.add(f'<path class="fl" style="animation-duration:2.2s" d="M{n2 + 14} {y}C{n2 + 80} {y} {n2 + 110} {y - 22} {n2 + 165} {y - 26 - k * 3}" '
              f'stroke="{INK2}" stroke-opacity=".35" stroke-width="2" fill="none" stroke-linecap="round"/>')
    return s


def _lock(s: SVG, x: float, y: float, color: str, cls: str = "") -> None:
    c = f' class="{cls}"' if cls else ""
    s.add(f'<g{c}><path d="M{x - 5} {y - 3}V{y - 8}a5 5 0 0 1 10 0V{y - 3}" fill="none" stroke="{color}" stroke-width="1.8"/>'
          f'<rect x="{x - 8}" y="{y - 3}" width="16" height="12" rx="2" fill="{color}"/></g>')


def handover() -> SVG:
    s = _tile("handover-demo: a working prototype of a single property record for a proptech supply team. "
              "Required fields per stage block incomplete records, and signing generates the handover to "
              "renovations automatically. Built with Next.js, TypeScript and Tailwind CSS.",
              "proptech prototype", "repo", "handover-demo",
              "One property record for a proptech supply team. Required fields block each stage, and "
              "signing hands the property over to renovations automatically.",
              ["Next.js", "TypeScript", "Tailwind CSS"])
    y = 118
    xs = [72, 230, 388, 528]
    labels = ["record", "checks", "signature", "renovations"]
    s.add(f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{LINE}" stroke-width="2"/>')
    # gates between stations
    for gx in [(xs[0] + xs[1]) / 2, (xs[1] + xs[2]) / 2, (xs[2] + xs[3]) / 2]:
        s.add(f'<path d="M{gx} {y - 26}V{y + 26}" stroke="{ORANGE}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="4 3"/>')
    for i, (x, lab) in enumerate(zip(xs, labels)):
        col = ORANGE if i == 3 else CYAN
        s.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{BG}" stroke="{LINE}" stroke-width="2"/>')
        s.add(f'<circle class="rg{i}" cx="{x}" cy="{y}" r="22" fill="none" stroke="{col}" stroke-width="2.4" '
              f'pathLength="100" transform="rotate(-90 {x} {y})"/>')
        s.text(lab, x, y + 52, "mono", 13, INK2, anchor="middle")
    # completed record token travelling with pauses; ring of each station completes on arrival
    T = 8.0
    stops = [(0, 14), (24, 36), (48, 60), (72, 92)]
    frames = []
    for i, (a, b) in enumerate(stops):
        dx = xs[i] - xs[0]
        frames.append(f"{a}%{{transform:translateX({dx}px)}}{b}%{{transform:translateX({dx}px)}}")
    s.style(f".tok{{animation:tok {T}s cubic-bezier(.5,0,.3,1) infinite}}@keyframes tok{{{''.join(frames)}"
            f"96%{{transform:translateX({xs[3] - xs[0]}px);opacity:1}}100%{{transform:translateX({xs[3] - xs[0]}px);opacity:0}}}}")
    for i, (a, b) in enumerate(stops):
        s.style(f".rg{i}{{stroke-dasharray:100;stroke-dashoffset:0;animation:rg{i} {T}s linear infinite}}"
                f"@keyframes rg{i}{{0%{{stroke-dashoffset:100}}{a}%{{stroke-dashoffset:100}}"
                f"{b}%{{stroke-dashoffset:0}}97%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}")
    s.add(f'<g class="tok"><rect x="{xs[0] - 9}" y="{y - 11}" width="18" height="22" rx="2" fill="{CYAN}"/>'
          f'<path d="M{xs[0] - 4} {y - 4}H{xs[0] + 4}M{xs[0] - 4} {y + 1}H{xs[0] + 4}M{xs[0] - 4} {y + 6}H{xs[0] + 1}" stroke="{BG}" stroke-width="1.6"/></g>')
    # an incomplete record bounces off the first gate
    g1 = (xs[0] + xs[1]) / 2
    s.style(f".bad{{opacity:0;animation:bad {T}s ease-in-out infinite}}"
            f"@keyframes bad{{0%,30%{{opacity:0;transform:translateX(0)}}36%{{opacity:1}}44%{{transform:translateX({g1 - xs[0] - 22}px)}}"
            f"48%{{transform:translateX({g1 - xs[0] - 34}px)}}52%{{transform:translateX({g1 - xs[0] - 24}px);opacity:1}}62%,100%{{opacity:0;transform:translateX({g1 - xs[0] - 24}px)}}}}"
            f".lk{{opacity:0;animation:lk {T}s ease-out infinite}}@keyframes lk{{0%,43%{{opacity:0}}46%,58%{{opacity:1}}64%,100%{{opacity:0}}}}")
    by = y - 52
    s.add(f'<path d="M{xs[0]} {by}H{g1}" stroke="{LINE}" stroke-dasharray="2 4"/>')
    s.add(f'<g class="bad"><rect x="{xs[0] - 9}" y="{by - 11}" width="18" height="22" rx="2" fill="{BG}" '
          f'stroke="{ORANGE}" stroke-width="1.8" stroke-dasharray="3 2"/></g>')
    _lock(s, g1, by + 2, ORANGE, "lk")
    s.text("incomplete records stop at the gate", 28, 222, "mono", 13, DIM)
    return s


def portfolio() -> SVG:
    s = _tile("portfolio: work-in-progress bilingual personal site with an interactive three.js point cloud "
              "and an AI agent, built on the Claude API, that answers questions about my work.",
              "personal site · wip", "repo", "portfolio",
              "Bilingual personal site with an interactive point cloud and an AI agent that answers "
              "questions about my work. Work in progress.",
              ["Next.js", "three.js", "Claude API", "TypeScript"])
    rnd = random.Random(5)
    cx, cy, R = 214, 120, 86
    n = 150
    T = 9.0
    golden = math.pi * (3 - math.sqrt(5))
    rot = 0.6
    dots = []
    for i in range(n):
        yy = 1 - (i / (n - 1)) * 2
        r = math.sqrt(1 - yy * yy)
        th = golden * i
        x3, z3 = math.cos(th) * r, math.sin(th) * r
        # tilt around x for depth
        y3 = yy * math.cos(rot) - z3 * math.sin(rot)
        z3 = yy * math.sin(rot) + z3 * math.cos(rot)
        px, py = cx + x3 * R, cy + y3 * R
        depth = (z3 + 1) / 2
        sx, sy = rnd.uniform(24, 400), rnd.uniform(56, 214)
        dots.append((px, py, sx, sy, depth))
    css = []
    body = []
    for i, (px, py, sx, sy, d) in enumerate(dots):
        dx, dy = sx - px, sy - py
        css.append(f"@keyframes q{i}{{0%,12%,92%,100%{{transform:translate({f(dx)}px,{f(dy)}px)}}38%,70%{{transform:translate(0,0)}}}}")
        col = CYAN if d > 0.35 else "#2C6E78"
        body.append(f'<circle style="animation:q{i} {T}s cubic-bezier(.6,0,.3,1) {f(rnd.uniform(0, .5))}s infinite" '
                    f'cx="{f(px)}" cy="{f(py)}" r="{f(1.2 + d * 1.8)}" fill="{col}" fill-opacity="{f(.35 + d * .65)}"/>')
    s.style("".join(css))
    s.add('<g clip-path="url(#vis)">' + "".join(body) + "</g>")
    # chat bubble
    bx, by, bw, bh = 384, 92, 188, 58
    s.add(f'<path d="M{bx} {by}h{bw}a6 6 0 0 1 6 6v{bh - 12}a6 6 0 0 1-6 6H{bx + 26}l-12 12v-12h-{14}a6 6 0 0 1-6-6V{by + 6}a6 6 0 0 1 6-6z" '
          f'transform="translate(-6 0)" fill="{PANEL}" stroke="{LINE}"/>')
    s.text("ask my agent", bx + 10, by + 24, "mono5", 14, INK)
    s.style(".ty{animation:ty 1.2s ease-in-out infinite}@keyframes ty{0%,100%{opacity:.25}40%{opacity:1}}")
    for k in range(3):
        s.add(f'<circle class="ty" style="animation-delay:{k * .18:.2f}s" cx="{bx + 16 + k * 12}" cy="{by + 42}" r="3.2" fill="{CYAN}"/>')
    # language toggle
    s.add(f'<rect x="{bx + 64}" y="{by + 96}" width="104" height="30" rx="15" fill="none" stroke="{LINE}"/>'
          f'<rect x="{bx + 67}" y="{by + 99}" width="49" height="24" rx="12" fill="{ORANGE}" fill-opacity=".9"/>')
    s.text("EN", bx + 91, by + 116, "mono5", 13, BG, anchor="middle")
    s.text("ES", bx + 142, by + 116, "mono5", 13, INK2, anchor="middle")
    return s


def build(today=None) -> dict[str, SVG]:
    return {"project-jobhunt": jobhunt(), "project-oleacarb": oleacarb(),
            "project-handover": handover(), "project-portfolio": portfolio()}
