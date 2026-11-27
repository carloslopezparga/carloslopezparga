"""'Right now' tiles: role, degree progress, learning, honours."""
import math
import random
from datetime import date

from svgkit import (BG, CYAN, CYAN_D, DIM, INK, INK2, LINE, ORANGE, ORANGE_D, PANEL,
                    SVG, f, tile_frame)

W, H = 600, 304
DEG_START, DEG_END = date(2023, 9, 1), date(2028, 6, 30)


def _months(a: date, b: date) -> float:
    return (b.year - a.year) * 12 + (b.month - a.month) + (b.day - a.day) / 30.4


def _head(s: SVG, title: str, sub: str) -> None:
    s.text(title, 32, 116, "display6", 38, INK)
    s.text(sub, 32, 152, "sans", 20, INK2)


def role(today: date) -> SVG:
    s = SVG(W, H, "Role: Tech Ops Intern at PropHero since November 2026, automating workflows "
                  "between Operations and Tech with scripting, low-code and AI.")
    tile_frame(s, "role", accent=CYAN)
    # live dot
    s.style(".live{animation:live 1.6s ease-in-out infinite}@keyframes live{50%{opacity:.25}}")
    s.add(f'<circle class="live" cx="{W - 72}" cy="38" r="5" fill="{CYAN}"/>')
    s.text("now", W - 32, 43, "mono", 15, CYAN, anchor="end")
    _head(s, "Tech Ops Intern", "PropHero · since November 2026")

    y = 218
    for x, label in [(32, "Operations"), (W - 32 - 128, "Tech")]:
        s.add(f'<rect x="{x}" y="{y - 24}" width="128" height="48" rx="6" fill="{PANEL}" stroke="{LINE}"/>')
        s.text(label, x + 64, y + 6, "sans5", 18, INK, anchor="middle")
    x1, x2 = 160, W - 160
    s.add(f'<path d="M{x1} {y}H{x2}" stroke="{LINE}" stroke-width="2"/>')
    stations = [(205, "scripting"), (300, "low-code"), (395, "AI")]
    for x, lab in stations:
        s.add(f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{CYAN}" stroke-width="1.8"/>')
        s.text(lab, x, y + 44, "mono", 14, DIM, anchor="middle")
    dist = x2 - x1
    s.style(f".run{{animation:run 3s linear infinite;opacity:0}}"
            f"@keyframes run{{0%{{transform:translateX(0);opacity:0}}8%,92%{{opacity:1}}"
            f"100%{{transform:translateX({dist}px);opacity:0}}}}"
            f".back{{animation:back 4.5s linear infinite;opacity:0}}"
            f"@keyframes back{{0%{{transform:translateX(0);opacity:0}}8%,92%{{opacity:1}}"
            f"100%{{transform:translateX(-{dist}px);opacity:0}}}}")
    for i in range(3):
        s.add(f'<circle class="run" style="animation-delay:{i}s" cx="{x1}" cy="{y}" r="4" fill="{CYAN}"/>')
    for i in range(2):
        s.add(f'<circle class="back" style="animation-delay:{i * 2.25 + .6}s" cx="{x2}" cy="{y - 9}" r="3" fill="{ORANGE}"/>')
    return s


def degree(today: date) -> SVG:
    total = _months(DEG_START, DEG_END)
    done = max(0.0, min(total, _months(DEG_START, today)))
    pct = round(done / total * 100)
    s = SVG(W, H, f"Degree: Industrial Technologies Engineering at ETSII-UPM, Intelligent Systems "
                  f"specialty. {pct}% of the way from September 2023 to graduation in June 2028.")
    tile_frame(s, "degree", f"{pct}% complete", accent=CYAN)
    _head(s, "Industrial Technologies", "Engineering · ETSII-UPM · Intelligent Systems")

    x0, x1, y = 32, W - 32, 228
    span = x1 - x0
    X = lambda m: x0 + span * m / total
    # thesis bracket
    tx = X(_months(DEG_START, date(2028, 1, 15)))
    s.add(f'<path d="M{f(tx)} {y - 30}V{y - 36}H{x1}V{y - 30}" fill="none" stroke="{DIM}"/>')
    s.text("thesis", (tx + x1) / 2, y - 42, "mono", 13, DIM, anchor="middle")
    # track
    s.add(f'<rect x="{x0}" y="{y - 6}" width="{span}" height="12" rx="2" fill="none" stroke="{LINE}" stroke-dasharray="3 3"/>')
    s.defs.append(f'<linearGradient id="dg" x1="0" x2="1"><stop offset="0" stop-color="{CYAN_D}"/>'
                  f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>')
    s.add(f'<rect x="{x0}" y="{y - 6}" width="{f(X(done) - x0)}" height="12" rx="2" fill="url(#dg)"/>')
    s.defs.append(f'<clipPath id="dclip"><rect x="{x0}" y="{y - 6}" width="{f(X(done) - x0)}" height="12" rx="2"/></clipPath>'
                  '<linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                  '<stop offset=".5" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    s.style(f".gl{{animation:gl 4s ease-in-out infinite}}@keyframes gl{{0%{{transform:translateX(0)}}70%,100%{{transform:translateX({f(X(done) - x0 + 90)}px)}}}}")
    s.add(f'<g clip-path="url(#dclip)"><rect class="gl" x="{x0 - 90}" y="{y - 6}" width="80" height="12" fill="url(#gl)"/></g>')
    # academic-year ticks
    for k in range(6):
        m = _months(DEG_START, date(2023 + k, 9, 1)) if k < 5 else total
        xx = X(min(m, total))
        s.add(f'<path d="M{f(xx)} {y + 10}V{y + 18}" stroke="{DIM}"/>')
        if k < 5:
            nxt = X(min(_months(DEG_START, date(2024 + k, 9, 1)), total))
            s.text(f"{23 + k}/{24 + k}", (xx + nxt) / 2, y + 40, "mono", 14, DIM, anchor="middle")
    # today marker
    tdx = X(done)
    s.style(".pin{animation:pin 2s ease-in-out infinite}@keyframes pin{50%{opacity:.35}}")
    s.add(f'<path d="M{f(tdx)} {y - 22}V{y + 14}" stroke="{ORANGE}" stroke-width="2"/>'
          f'<circle class="pin" cx="{f(tdx)}" cy="{y - 22}" r="4" fill="{ORANGE}"/>')
    s.text("today", tdx - 8, y - 16, "mono5", 13, ORANGE, anchor="end")
    return s


def learning(today: date) -> SVG:
    topics = ["search", "knowledge", "uncertainty", "optimization", "learning", "neural nets", "language"]
    s = SVG(W, H, "Learning: Harvard's CS50 courses in Python, SQL and AI. The diagram follows the CS50 AI "
                  "syllabus: search, knowledge, uncertainty, optimization, learning, neural networks, language.")
    tile_frame(s, "learning", "2026–27", accent=CYAN)
    _head(s, "CS50", "Harvard's Python, SQL and AI courses")
    s.text("cs50 ai, lecture by lecture", 32, 284, "mono", 13, DIM)

    y = 222
    xs = [64 + i * (W - 128) / 6 for i in range(7)]
    s.add(f'<path d="M{f(xs[0])} {y}H{f(xs[-1])}" stroke="{LINE}" stroke-width="2"/>')
    period = 7.0
    s.style(f".tk{{stroke-dasharray:8 120;stroke-dashoffset:8;animation:tk {period}s linear infinite}}"
            f"@keyframes tk{{0%{{stroke-dashoffset:8}}85%,100%{{stroke-dashoffset:-100}}}}"
            f".nd{{animation:nd {period}s ease-out infinite;opacity:0}}"
            f"@keyframes nd{{0%{{opacity:0}}3%{{opacity:1}}30%{{opacity:.0}}100%{{opacity:0}}}}")
    s.add(f'<path class="tk" d="M{f(xs[0])} {y}H{f(xs[-1])}" pathLength="100" stroke="{CYAN}" stroke-width="2.5" '
          f'stroke-linecap="round"/>')
    for i, (x, t) in enumerate(zip(xs, topics)):
        delay = i / 6 * period * 0.85
        s.add(f'<circle class="nd" style="animation-delay:{delay:.2f}s" cx="{f(x)}" cy="{y}" r="13" fill="{CYAN}" fill-opacity=".22"/>')
        last = i == len(xs) - 1
        s.add(f'<circle cx="{f(x)}" cy="{y}" r="6.5" fill="{BG}" stroke="{ORANGE if last else CYAN}" stroke-width="2"/>')
        above = i % 2 == 0
        s.text(t, x, y - 22 if above else y + 34, "mono", 14, INK2, anchor="middle")
    return s


def honours(today: date) -> SVG:
    s = SVG(W, H, "Honours: Matrícula de Honor, the top grade, in Statistics and in Design of Experiments "
                  "and Regression.")
    tile_frame(s, "honours", "top grade ×2", accent=ORANGE)
    _head(s, "Matrícula de Honor", "Statistics · Design of Experiments & Regression")

    # gaussian
    gx0, gx1, base, peak = 40, 268, 262, 178
    pts = []
    for i in range(121):
        z = -3 + 6 * i / 120
        pts.append((gx0 + (gx1 - gx0) * i / 120, base - (base - peak) * math.exp(-z * z / 2)))
    d = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts)
    cut = 1.5
    tail = [(x, y) for (x, y), i in zip(pts, range(121)) if -3 + 6 * i / 120 >= cut]
    td = f"M{f(tail[0][0])} {base}" + "".join(f"L{f(x)} {f(y)}" for x, y in tail) + f"L{f(tail[-1][0])} {base}Z"
    s.add(f'<path d="M{gx0} {base}H{gx1}" stroke="{LINE}"/>')
    s.add(f'<path class="tail" d="{td}" fill="{ORANGE}" fill-opacity=".28" stroke="none"/>')
    s.style(".draw{stroke-dasharray:100;animation:draw 7s cubic-bezier(.3,.6,.2,1) infinite}"
            "@keyframes draw{0%{stroke-dashoffset:100;opacity:1}25%,85%{stroke-dashoffset:0;opacity:1}95%{opacity:0}100%{stroke-dashoffset:100;opacity:0}}"
            ".tail{animation:tail 7s ease-out infinite}@keyframes tail{0%,15%{opacity:0}30%,85%{opacity:1}95%,100%{opacity:0}}")
    s.add(f'<path class="draw" pathLength="100" d="{d}" fill="none" stroke="{CYAN}" stroke-width="2.2"/>')
    tx = tail[0][0]
    s.add(f'<path d="M{f(tx)} {base}V{peak + 30}" stroke="{ORANGE}" stroke-dasharray="3 3"/>')
    s.text("statistics", (gx0 + gx1) / 2, 286, "mono", 13, DIM, anchor="middle")

    # regression scatter
    rx0, rx1, ry0, ry1 = 330, 568, 176, 262
    s.add(f'<path d="M{rx0} {ry0}V{ry1}H{rx1}" fill="none" stroke="{LINE}"/>')
    rnd = random.Random(3)
    pts = []
    for i in range(22):
        t = (i + rnd.random()) / 22
        x = rx0 + 14 + t * (rx1 - rx0 - 24)
        y = ry1 - 10 - t * (ry1 - ry0 - 26) + rnd.gauss(0, 9)
        pts.append((x, y))
    s.add("".join(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.2" fill="{CYAN}" fill-opacity=".85"/>' for x, y in pts))
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    b = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    a = my - b * mx
    lx0, lx1 = rx0 + 6, rx1 - 4
    s.add(f'<path class="draw" pathLength="100" d="M{lx0} {f(a + b * lx0)}L{lx1} {f(a + b * lx1)}" '
          f'stroke="{ORANGE}" stroke-width="2.4" stroke-linecap="round"/>')
    s.text("regression", (rx0 + rx1) / 2, 286, "mono", 13, DIM, anchor="middle")
    return s


def build(today: date) -> dict[str, SVG]:
    return {"now-role": role(today), "now-degree": degree(today),
            "now-learning": learning(today), "now-honours": honours(today)}
