"""Feature card for Cool Evolve: the evolutionary loop and the roadmap with a live 'today' marker."""
import math
import random
from datetime import date

from svgkit import (BG, CYAN, CYAN_D, DIM, INK, INK2, LINE, ORANGE, ORANGE_D, PANEL,
                    SVG, arrow, f, tile_frame)

W, H = 1200, 630

PHASES = [  # from the CoolEvolve README roadmap
    ("F0", "base", date(2026, 10, 1), date(2026, 12, 1)),
    ("F1", "MVP", date(2026, 12, 1), date(2027, 3, 1)),
    ("F2", "rigour", date(2027, 3, 1), date(2027, 6, 15)),
    ("F3", "paper", date(2027, 6, 15), date(2027, 9, 1)),
    ("F4", "pilot", date(2027, 9, 1), date(2028, 1, 1)),
    ("F5", "thesis & launch", date(2028, 1, 1), date(2028, 7, 1)),
]
STATIONS = [
    ("Propose", "LLM rewrites the best code"),
    ("Simulate", "Sinergym + EnergyPlus"),
    ("Score", "energy + thermal penalty"),
    ("Select", "best programs survive"),
]


def build(today: date) -> dict[str, SVG]:
    cur = next((p for p in PHASES if p[2] <= today < p[3]), None)
    phase = f"phase {cur[0]}" if cur else "in progress"
    s = SVG(W, H, "Cool Evolve, final-year thesis built as a startup: an AI agent that writes, simulates, "
                  "scores and evolves controller code to cut data-centre cooling energy. "
                  f"Currently {phase}, in development.",
            "Evolutionary loop: propose, simulate, score, select. Roadmap from October 2026 to June 2028.")
    tile_frame(s, "building now", "final-year thesis · ETSII-UPM", accent=ORANGE)

    # ── left: copy ──
    s.text("Cool Evolve", 40, 158, "display", 74, INK)
    y = s.paragraph("An AI agent that discovers industrial control algorithms.", 42, 210, 500,
                    "sans5", 27, 1.3, INK)
    y = s.paragraph("First mission: cooling the infrastructure of AI. The output is readable, auditable "
                    "controller code, not an opaque network.", 42, y + 52, 500, "sans", 20, 1.45, INK2)
    cx = 42
    for t in ["Python", "LLM-guided evolution", "Sinergym + EnergyPlus"]:
        cx += s.chip(t, cx, y + 30, 14, INK2, h=30) + 8
    s.chip(f"{phase} · in development", 42, y + 68, 14, ORANGE, stroke=ORANGE, h=30)
    copy_bottom = y + 98

    # ── right: evolutionary loop ──
    ox, oy, R = 868, 268, 120
    s.add(f'<circle cx="{ox}" cy="{oy}" r="{R}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    s.style(".orb{stroke-dasharray:9 91;animation:orb 6s linear infinite}@keyframes orb{to{stroke-dashoffset:-100}}"
            ".orb2{stroke-dasharray:2 98;animation:orb 6s linear infinite}")
    s.add(f'<circle class="orb" cx="{ox}" cy="{oy}" r="{R}" pathLength="100" fill="none" stroke="{CYAN}" '
          f'stroke-width="3" stroke-linecap="round" transform="rotate(-90 {ox} {oy})"/>')
    s.add(f'<circle class="orb" style="animation-delay:-3s" cx="{ox}" cy="{oy}" r="{R}" pathLength="100" fill="none" '
          f'stroke="{CYAN}" stroke-opacity=".5" stroke-width="3" stroke-linecap="round" transform="rotate(-90 {ox} {oy})"/>')
    # direction chevrons (clockwise) between stations
    for k in range(4):
        a = math.radians(90 * k)
        px, py = ox + R * math.cos(a), oy + R * math.sin(a)
        deg = math.degrees(a) + 90
        s.add(f'<path d="M-5 -6L3 0L-5 6" transform="translate({f(px)} {f(py)}) rotate({f(deg)})" fill="none" '
              f'stroke="{CYAN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    # stations; the active one lights in sequence with the orbit
    period = 6.0
    s.style(f".st{{opacity:0;animation:st {period}s linear infinite}}"
            f"@keyframes st{{0%{{opacity:.95}}18%{{opacity:.95}}26%,100%{{opacity:0}}}}")
    for k, (name, sub) in enumerate(STATIONS):
        a = math.radians(-45 + 90 * k)
        px, py = ox + R * math.cos(a), oy + R * math.sin(a)
        bw = max(FW(name, "sans6", 19), FW(sub, "mono", 13)) + 28
        bh = 54
        right = math.cos(a) > 0
        bx = px - 22 if right else px - bw + 22
        by = py - bh / 2
        s.add(f'<circle cx="{f(px)}" cy="{f(py)}" r="5" fill="{ORANGE}"/>')
        s.add(f'<rect x="{f(bx)}" y="{f(by)}" width="{f(bw)}" height="{bh}" rx="6" fill="{PANEL}" stroke="{LINE}"/>')
        s.add(f'<rect class="st" style="animation-delay:{0.75 + k * period / 4 - 0.15:.2f}s" x="{f(bx)}" y="{f(by)}" '
              f'width="{f(bw)}" height="{bh}" rx="6" fill="none" stroke="{ORANGE}" stroke-width="1.6"/>')
        s.text(name, bx + 14, by + 23, "sans6", 19, INK)
        s.text(sub, bx + 14, by + 42, "mono", 13, INK2)
    # population in the centre: programs that get replaced generation after generation
    rnd = random.Random(4)
    s.text("population", ox, oy + 58, "mono", 13, DIM, anchor="middle")
    css = []
    for i in range(4):
        for j in range(5):
            x, y2 = ox - 40 + j * 20, oy - 34 + i * 18
            d = rnd.uniform(0, period)
            elite = rnd.random() < 0.22
            col = ORANGE if elite else CYAN
            s.add(f'<rect class="pg" style="animation-delay:{-d:.2f}s" x="{x - 6}" y="{y2 - 5}" width="12" height="10" rx="1.5" '
                  f'fill="{col}" fill-opacity="{.9 if elite else .55}"/>')
    s.style(f".pg{{animation:pg {period}s steps(1) infinite}}@keyframes pg{{0%{{opacity:1}}50%{{opacity:.25}}62%{{opacity:1}}}}")

    # ── bottom: roadmap ──
    t0, t1 = date(2026, 10, 1), date(2028, 7, 1)
    x0, x1 = 40, W - 40
    span = (t1 - t0).days
    X = lambda d: x0 + (x1 - x0) * (d - t0).days / span
    top = max(copy_bottom + 66, 500)
    s.add(f'<path d="M32 {top - 40}H{W - 32}" stroke="{LINE}"/>')
    s.text("roadmap", 40, top - 12, "mono5", 15, INK2)
    s.text("from the project README · today marker updates weekly", W - 40, top - 12, "mono", 13, DIM, anchor="end")
    bh, by = 34, top + 6
    for code, name, a, b in PHASES:
        xa, xb = X(a) + 2, X(b) - 2
        past = b <= today
        now = a <= today < b
        fill = CYAN_D if past else PANEL
        stroke = CYAN if (past or now) else LINE
        s.add(f'<rect x="{f(xa)}" y="{by}" width="{f(xb - xa)}" height="{bh}" rx="4" fill="{fill}" stroke="{stroke}"/>')
        if now:
            s.add(f'<rect x="{f(xa)}" y="{by}" width="{f(X(today) - xa)}" height="{bh}" rx="4" fill="{CYAN}" fill-opacity=".28"/>')
        label = f"{code} {name}"
        s.text(label, xa + 10, by + 22, "mono5", 13, INK if (past or now) else INK2)
    # month ticks + year labels
    for yy in (2026, 2027, 2028):
        for mm in range(1, 13):
            d = date(yy, mm, 1)
            if t0 <= d <= t1:
                xx = X(d)
                major = mm == 1
                s.add(f'<path d="M{f(xx)} {by + bh + 8}V{by + bh + (18 if major else 13)}" stroke="{DIM if major else LINE}"/>')
                if major or d == t0:
                    s.text(f"{d.strftime('%b')} {yy}", xx + (0 if d == t0 else 0), by + bh + 36, "mono", 13, DIM,
                           anchor="start" if d == t0 else "middle")
    s.text("Jun 2028", X(date(2028, 6, 30)), by + bh + 36, "mono", 13, DIM, anchor="end")
    if t0 <= today <= t1:
        tx = X(today)
        s.style(".tp{animation:tp 2s ease-in-out infinite}@keyframes tp{50%{opacity:.35}}")
        s.add(f'<path d="M{f(tx)} {by - 12}V{by + bh + 6}" stroke="{ORANGE}" stroke-width="2"/>'
              f'<circle class="tp" cx="{f(tx)}" cy="{by - 12}" r="4" fill="{ORANGE}"/>')
        s.text("today", tx + 8, by - 8, "mono5", 13, ORANGE)
    return {"coolevolve": s}


def FW(text, font, size):
    from svgkit import FONTS
    return FONTS[font].width(text, size)
