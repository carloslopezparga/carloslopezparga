"""Stack card: tools wired to the projects that use them, plus code by language from the GitHub API."""
import json
import random
from pathlib import Path

from svgkit import (BG, CYAN, DIM, INK, INK2, LINE, ORANGE, PANEL, SVG, FONTS, f, tile_frame)

W, H = 1200, 664
DATA = Path(__file__).resolve().parent.parent / "data" / "languages.json"

LEFT = ["Python", "TypeScript", "SQL", "LLMs · Claude", "n8n"]
HUBS = ["Job Hunt Copilot", "Cool Evolve", "Quant Vol Stack", "Oleacarb", "Motion Forge", "Portfolio",
        "Automations", "This Profile"]
RIGHT = ["Next.js", "Astro", "Svelte", "Tailwind CSS", "three.js", "GSAP", "Remotion", "d3", "SQLite", "Jinja2",
         "pytest", "Playwright", "Telegram bots", "Vercel", "GitHub Actions"]
USES = {
    "Job Hunt Copilot": (["Python", "SQL", "LLMs · Claude"], ["SQLite", "Jinja2", "pytest", "Telegram bots"]),
    "Cool Evolve": (["Python", "LLMs · Claude", "TypeScript"], []),
    "Quant Vol Stack": (["Python"], ["pytest"]),
    "Oleacarb": (["TypeScript"], ["Astro", "Svelte", "d3", "three.js", "Playwright", "Vercel"]),
    "Motion Forge": (["TypeScript", "LLMs · Claude"], ["Next.js", "three.js", "GSAP", "Remotion"]),
    "Portfolio": (["TypeScript", "LLMs · Claude"], ["Next.js", "Tailwind CSS", "three.js", "Vercel"]),
    "Automations": (["n8n", "LLMs · Claude"], []),
    "This Profile": (["Python"], ["Remotion", "GitHub Actions"]),
}
LANG_COLORS = ["#3FD0E0", "#FF6A2B", "#2A8C99", "#FFB38F", "#8FE6EF", "#B54A22", "#3A4A5C"]


def _languages():
    data = json.loads(DATA.read_text())
    tot = {}
    for langs in data["repos"].values():
        for k, v in langs.items():
            tot[k] = tot.get(k, 0) + v
    items = sorted(tot.items(), key=lambda kv: -kv[1])
    total = sum(tot.values())
    top = items[:6]
    rest = sum(v for _, v in items[6:])
    if rest:
        top.append(("Other", rest))
    return [(k, v / total) for k, v in top], len(data["repos"]), data.get("fetched", "")


def build(today=None) -> dict[str, SVG]:
    langs, nrepos, fetched = _languages()
    alt = ", ".join(f"{k} {p * 100:.0f}%" for k, p in langs)
    s = SVG(W, H, "Stack: Python, TypeScript, SQL, LLMs and n8n, wired to the projects that use them "
                  "(Job Hunt Copilot, Cool Evolve, Quant Vol Stack, Oleacarb, Motion Forge, Portfolio, Automations, This Profile) "
                  "and to the frameworks and tools behind each one. "
                  f"Public code by language: {alt}.")
    tile_frame(s, "stack", "tools wired to the projects that use them", accent=CYAN)

    gy0, gy1 = 122, 480
    xl, xh, xr = 236, 600, 930
    ly = {n: gy0 + 40 + i * (gy1 - gy0 - 80) / (len(LEFT) - 1) for i, n in enumerate(LEFT)}
    hy = {n: gy0 + 10 + i * (gy1 - gy0 - 20) / (len(HUBS) - 1) for i, n in enumerate(HUBS)}
    ry = {n: gy0 + i * (gy1 - gy0) / (len(RIGHT) - 1) for i, n in enumerate(RIGHT)}

    for x, lab in [(xl, "languages & AI"), (xh, "projects"), (xr, "frameworks & tooling")]:
        s.text(lab, x, 94, "mono", 13, DIM, anchor="end" if x == xl else ("middle" if x == xh else "start"))

    def curve(x1, y1, x2, y2):
        dx = (x2 - x1) * 0.5
        return f"M{f(x1)} {f(y1)}C{f(x1 + dx)} {f(y1)} {f(x2 - dx)} {f(y2)} {f(x2)} {f(y2)}"

    hub_w = {h: FONTS["mono5"].width(h, 15) + 30 for h in HUBS}
    edges = []
    for h, (ins, outs) in USES.items():
        for n in ins:
            edges.append((curve(xl + 10, ly[n], xh - hub_w[h] / 2, hy[h]), 0))
        for n in outs:
            edges.append((curve(xh + hub_w[h] / 2, hy[h], xr - 10, ry[n]), 1))
    s.add("".join(f'<path d="{d}" fill="none" stroke="#24384A" stroke-width="1.4"/>' for d, _ in edges))

    # signals: left->hub, then hub->right
    rnd = random.Random(9)
    T = 6.0
    s.style(f".sg{{stroke-dasharray:10 120;stroke-dashoffset:10;opacity:0;animation:sg {T}s cubic-bezier(.45,0,.55,1) infinite}}"
            f"@keyframes sg{{0%{{stroke-dashoffset:10;opacity:1}}16%{{stroke-dashoffset:-100;opacity:1}}"
            f"17%,100%{{opacity:0;stroke-dashoffset:-100}}}}")
    sig = []
    for d, side in edges:
        delay = rnd.uniform(0, T * .5) + side * T * 0.18
        sig.append(f'<path class="sg" style="animation-delay:{delay:.2f}s" d="{d}" pathLength="100" fill="none" '
                   f'stroke="{CYAN if side == 0 else ORANGE}" stroke-width="2.2" stroke-linecap="round"/>')
    s.add("".join(sig))

    for n, y in ly.items():
        s.add(f'<circle cx="{xl + 10}" cy="{f(y)}" r="5" fill="{BG}" stroke="{CYAN}" stroke-width="2"/>')
        s.text(n, xl - 6, y + 6, "sans5", 18, INK, anchor="end")
    for n, y in ry.items():
        s.add(f'<circle cx="{xr - 10}" cy="{f(y)}" r="4" fill="{BG}" stroke="{ORANGE}" stroke-width="1.8"/>')
        s.text(n, xr + 4, y + 5, "mono", 15, INK2)
    for h, y in hy.items():
        w = hub_w[h]
        s.add(f'<rect x="{f(xh - w / 2)}" y="{f(y - 16)}" width="{f(w)}" height="32" rx="16" fill="{PANEL}" '
              f'stroke="{CYAN if h != "This Profile" else ORANGE}" stroke-opacity=".7"/>')
        s.text(h, xh, y + 5, "mono5", 15, INK, anchor="middle")

    # ── code by language ──
    top = 548
    s.add(f'<path d="M32 {top - 26}H{W - 32}" stroke="{LINE}"/>')
    s.text("public code by language", 40, top + 6, "mono5", 15, INK2)
    s.text(f"{nrepos} public repos · GitHub API · refreshed weekly", W - 40, top + 6, "mono", 13, DIM, anchor="end")
    bx0, bx1, by, bh = 40, W - 40, top + 26, 18
    x = bx0
    s.defs.append(f'<clipPath id="barclip"><rect x="{bx0}" y="{by}" width="{bx1 - bx0}" height="{bh}" rx="2"/></clipPath>'
                  '<linearGradient id="glint" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                  '<stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>')
    s.style(f".gl{{animation:gl 5s ease-in-out infinite}}@keyframes gl{{0%{{transform:translateX(0)}}60%,100%{{transform:translateX({bx1 - bx0 + 160}px)}}}}")
    for i, (k, p) in enumerate(langs):
        w = (bx1 - bx0) * p
        s.add(f'<rect x="{f(x)}" y="{by}" width="{f(max(w - 2, 1))}" '
              f'height="{bh}" rx="2" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>')
        x += w
    s.add(f'<g clip-path="url(#barclip)"><rect class="gl" x="{bx0 - 160}" y="{by}" width="140" height="{bh}" fill="url(#glint)"/></g>')
    # legend
    lx, ly2 = bx0, by + bh + 40
    for i, (k, p) in enumerate(langs):
        label = f"{k} {p * 100:.1f}%"
        s.add(f'<rect x="{f(lx)}" y="{ly2 - 11}" width="12" height="12" rx="2" fill="{LANG_COLORS[i % len(LANG_COLORS)]}"/>')
        s.text(k, lx + 20, ly2, "sans5", 16, INK)
        wk = FONTS["sans5"].width(k, 16)
        s.text(f"{p * 100:.1f}%", lx + 26 + wk, ly2, "mono", 14, INK2)
        lx += 26 + wk + FONTS["mono"].width(f"{p * 100:.1f}%", 14) + 34
    return {"stack": s}
