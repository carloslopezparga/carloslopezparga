"""Turn the 3D loops rendered by MotionForge into the animated cards of this page.

MotionForge (github.com/carloslopezparga/motionforge, `npm run perfil`) renders
each loop as a PNG sequence: the 3D scene and the labels pinned to it. This
script lays the card's own typography on top (drawn with svgkit, so it matches
every other card on the page), rounds the corners and writes:

    assets/motion/<name>.webp         the animated card (loops forever)
    assets/motion/<name>-still.webp   one frame, for visitors who prefer reduced motion

    python scripts/motion.py hero --frames ../motionforge/out/perfil/hero

Needs Pillow and rsvg-convert (librsvg) besides scripts/requirements.txt.
"""
from __future__ import annotations

import argparse
import io
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))

from svgkit import BG, CYAN, DIM, INK, INK2, LINE, ORANGE, SVG, FONTS, arrow, f  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "assets" / "motion"


# ── chrome: everything that is drawn over the 3D ─────────────────────────────

def _border(s: SVG, rx: float) -> None:
    s.add(f'<rect x="0.5" y="0.5" width="{s.w - 1}" height="{s.h - 1}" rx="{rx}" fill="none" stroke="{LINE}"/>')


TAGLINES = [
    "building AI agents & automations",
    "turning manual work into software",
    "statistics × code × engineering",
]
HERO_LOOP = 9.0


def _tagline_state(t: float) -> tuple[int, int, bool]:
    """Which line, how many characters and whether the cursor shows at time t."""
    seg = HERO_LOOP / len(TAGLINES)
    k = min(int(t // seg), len(TAGLINES) - 1)
    local = t - k * seg
    n = len(TAGLINES[k])
    typing, hold, erase = 1.25, 2.45, 0.35
    if local < typing:
        chars, cursor = int(n * local / typing), True
    elif local < hold:
        chars, cursor = n, int((local - typing) / 0.4) % 2 == 0
    elif local < hold + erase:
        chars, cursor = int(n * (1 - (local - hold) / erase)), True
    else:
        chars, cursor = 0, True
    return k, chars, cursor


def hero_chrome(t: float) -> tuple[tuple, SVG]:
    k, chars, cursor = _tagline_state(t)
    key = ("hero", k, chars, cursor)
    s = SVG(1200, 480, "hero chrome")
    # A soft shade behind the text column: the name always reads, whatever glows behind.
    s.defs.append('<linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#070B12" stop-opacity=".78"/>'
                  '<stop offset=".42" stop-color="#070B12" stop-opacity=".55"/>'
                  '<stop offset=".62" stop-color="#070B12" stop-opacity="0"/></linearGradient>')
    s.add('<rect width="1200" height="480" rx="14" fill="url(#shade)"/>')
    _border(s, 14)
    s.add(f'<rect x="40" y="31" width="8" height="8" fill="{ORANGE}"/>')
    s.text("carloslopezparga", 58, 40, "mono5", 14, INK2)
    s.text("fig. 01 — forward pass, rendered in 3D", 1160, 40, "mono", 14, DIM, anchor="end")
    s.add(f'<path d="M40 60H1160" stroke="{LINE}"/>')

    s.text("Carlos", 52, 160, "display", 88, INK)
    w2 = s.text("López Parga", 52, 248, "display", 88, INK)
    s.add(f'<rect x="{f(52 + w2 + 10)}" y="227" width="15" height="15" fill="{ORANGE}"/>')
    s.text("Industrial Technologies Engineering · ETSII-UPM", 54, 300, "sans5", 22, INK2)

    ty, x0 = 358, 82
    s.text(">", 54, ty, "mono5", 22, ORANGE)
    typed = TAGLINES[k][:chars]
    w = s.text(typed, x0, ty, "mono", 22, CYAN) if typed else 0.0
    if cursor:
        s.add(f'<rect x="{f(x0 + w + 2)}" y="{ty - 20}" width="11" height="25" fill="{CYAN}" opacity=".85"/>')

    cx = 54
    for label in ["Tech Ops Intern @ PropHero", "Intelligent Systems", "Madrid, ES"]:
        cx += s.chip(label, cx, 398, 14, INK2, fill="#070B12") + 10
    return key, s


# ── project cards ─────────────────────────────────────────────────────────────

CARD_W, CARD_H, VIS_H = 600, 440, 236

CARDS = {
    "jobhunt": dict(
        accent="#A08CFF", kicker="python cli · telegram bot", note="repo", title="Job Hunt Copilot",
        blurb="Finds internships on Greenhouse, Lever and Ashby, scores each one against my profile "
              "and drafts the application. It never applies on its own.",
        tags=["Python", "SQLite", "Jinja2", "pytest", "Telegram"]),
    "oleacarb": dict(
        accent="#B7CF54", kicker="team project · web", note="live site", title="Oleacarb",
        blurb="Site for our plant design that turns olive pits into hard carbon for sodium-ion "
              "batteries: live process diagram, 3D plant and a Monte Carlo simulator.",
        tags=["Astro", "Svelte", "d3", "three.js", "Playwright"]),
    "quant": dict(
        accent="#3FB950", kicker="quant research · paper trading", note="private repo", title="Quant Vol Stack",
        blurb="Prices Polymarket's 5- and 15-minute Bitcoin Up/Down markets: HAR volatility and a "
              "Student-t give P(Up), and a fake-money simulator trades the edge after fees.",
        tags=["Python", "HAR", "Student-t", "WebSockets", "pytest"], link=False),
    "portfolio": dict(
        accent="#4F8BFF", kicker="personal site · wip", note="repo", title="Portfolio",
        blurb="Bilingual personal site with an interactive point cloud and an AI agent that answers "
              "questions about my work. Work in progress.",
        tags=["Next.js", "three.js", "Claude API", "TypeScript"]),
}


def _top_scrim(s: SVG, h: float, rx: float) -> None:
    sid = s.uid("scrim")
    s.defs.append(f'<linearGradient id="{sid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070B12" stop-opacity=".82"/>'
                  f'<stop offset="1" stop-color="#070B12" stop-opacity="0"/></linearGradient>')
    s.add(f'<rect x="1" y="1" width="{s.w - 2}" height="{h}" rx="{rx}" fill="url(#{sid})"/>')


def card_chrome(name: str):
    c = CARDS[name]

    def build(t: float) -> tuple[tuple, SVG]:
        s = SVG(CARD_W, CARD_H, c["title"])
        _top_scrim(s, 62, 11)
        s.add(f'<rect x="28" y="28" width="8" height="8" fill="{c["accent"]}"/>')
        s.text(c["kicker"], 44, 37, "mono", 14, INK2)
        if c.get("link", True):
            s.text(c["note"], CARD_W - 50, 38, "mono5", 14, INK2, anchor="end")
            arrow(s, CARD_W - 40, 27, 12, INK2, "ne", 1.8)
        else:
            s.text(c["note"], CARD_W - 28, 38, "mono5", 14, DIM, anchor="end")
        # text panel
        s.add(f'<path d="M1 {VIS_H}H{CARD_W - 1}V{CARD_H - 12}A11 11 0 0 1 {CARD_W - 12} {CARD_H - 1}'
              f'H12A11 11 0 0 1 1 {CARD_H - 12}Z" fill="{BG}"/>')
        s.add(f'<path d="M1 {VIS_H}H{CARD_W - 1}" stroke="{LINE}"/>')
        s.add(f'<path d="M28 {VIS_H}H140" stroke="{c["accent"]}" stroke-width="2"/>')
        s.text(c["title"], 28, 290, "display", 38, INK)
        s.paragraph(c["blurb"], 28, 326, CARD_W - 56, "sans", 18, 1.42, INK2)
        x = 28
        for tag in c["tags"]:
            x += s.chip(tag, x, 392, 14, INK2, h=28) + 8
        _border(s, 12)
        return (name,), s

    return build


# ── Cool Evolve strip ─────────────────────────────────────────────────────────

def strip_chrome(t: float) -> tuple[tuple, SVG]:
    s = SVG(1200, 300, "Cool Evolve data hall")
    s.defs.append('<linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#070B12" stop-opacity=".85"/>'
                  '<stop offset=".38" stop-color="#070B12" stop-opacity=".6"/>'
                  '<stop offset=".56" stop-color="#070B12" stop-opacity="0"/></linearGradient>')
    s.add('<rect width="1200" height="300" rx="14" fill="url(#shade)"/>')
    s.add('<rect x="40" y="31" width="8" height="8" fill="#69C9FF"/>')
    s.text("fig. 02 — first mission", 58, 40, "mono5", 14, INK2)
    s.text("a data hall, rendered in 3D", 1160, 40, "mono", 14, DIM, anchor="end")
    s.add(f'<path d="M40 60H1160" stroke="{LINE}"/>')
    s.text("Cold air in, hot air out.", 40, 134, "display6", 36, INK)
    s.paragraph("The agent rewrites the controller that drives the fans and chillers, and keeps the "
                "version that runs this loop on the least energy.", 42, 176, 470, "sans", 19, 1.45, INK2)
    _border(s, 14)
    return ("strip",), s


# ── Motion Forge (motion lab) ─────────────────────────────────────────────────

MF_W, MF_H = 1200, 470
MF_BOX = (552, 84, 608, 342)
MF_ACCENT = "#FF5FA2"
FORMATS = ["Reveal", "Product", "Data city", "Exploded view", "Sketch to object", "Miniature"]
CLIP = 1.5  # seconds per format in the reel


def motionforge_chrome(t: float) -> tuple[tuple, SVG]:
    k = min(int(t // CLIP), len(FORMATS) - 1)
    s = SVG(MF_W, MF_H, "Motion Forge")
    s.add(f'<rect x="40" y="31" width="8" height="8" fill="{MF_ACCENT}"/>')
    s.text("motion lab · open-source template", 58, 40, "mono5", 14, INK2)
    s.text("repo", MF_W - 62, 41, "mono5", 14, INK2, anchor="end")
    arrow(s, MF_W - 52, 30, 12, INK2, "ne", 1.8)
    s.add(f'<path d="M40 60H{MF_W - 40}" stroke="{LINE}"/>')

    s.text("Motion Forge", 40, 150, "display", 60, INK)
    y = s.paragraph("3D motion graphics that run on the web and render to video from one GSAP timeline "
                    "per scene. Every animated card on this page was rendered with it.",
                    42, 196, 470, "sans", 19, 1.45, INK2)
    s.text("formats", 42, y + 50, "mono", 13, DIM)
    x, row = 42, y + 64
    for i, name in enumerate(FORMATS):
        w = FONTS["mono5"].width(name, 14) + 20
        if x + w > 512:
            x, row = 42, row + 38
        on = i == k
        x += s.chip(name, x, row, 14, BG if on else INK2, stroke=MF_ACCENT if on else LINE,
                    fill=MF_ACCENT if on else "none", font="mono5", h=28) + 8
    tx, ty = 42, MF_H - 48
    for tag in ["React Three Fiber", "GSAP", "Remotion", "Next.js"]:
        tx += s.chip(tag, tx, ty, 13, DIM, h=26) + 8

    # the screen: frame and a caption over its bottom edge
    bx, by, bw, bh = MF_BOX
    s.add(f'<rect x="{bx - 0.5}" y="{by - 0.5}" width="{bw + 1}" height="{bh + 1}" rx="9" fill="none" stroke="#2A3A4C"/>')
    cap = f"{k + 1:02d} / {len(FORMATS):02d} · {FORMATS[k].lower()}"
    cw = FONTS["mono5"].width(cap, 13) + 22
    s.add(f'<rect x="{bx + 14}" y="{by + bh - 40}" width="{f(cw)}" height="26" rx="4" fill="#070B12" fill-opacity=".78"/>')
    s.text(cap, bx + 25, by + bh - 22, "mono5", 13, INK)
    s.text("one timeline · web + video", bx + bw, by + bh + 26, "mono", 13, DIM, anchor="end")
    _border(s, 14)
    return ("mf", k), s


# ── footer ──────────────────────────────────────────────────────────────────

def footer_chrome(t: float) -> tuple[tuple, SVG]:
    W = 1200
    s = SVG(W, 230, "footer")
    s.add(f'<rect x="40" y="56" width="10" height="10" fill="{ORANGE}"/>')
    s.text("Open to internships in 2027", 62, 72, "display6", 40, INK)
    s.text("AI, automation and data · happy to talk", 64, 112, "sans", 20, INK2)
    bw, bh = 286, 64
    bx, by = W - 40 - bw, 46
    s.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{CYAN}"/>')
    s.text("LinkedIn", bx + 24, by + 30, "sans6", 22, BG)
    s.text("in/carloslopezparga", bx + 24, by + 50, "mono", 14, "#08343A")
    arrow(s, bx + bw - 42, by + 22, 20, BG, "ne", 2.6)
    _border(s, 14)
    return ("footer",), s


class Piece:
    def __init__(self, size, rx, chrome, width, still, box=None):
        self.size, self.rx, self.chrome, self.width, self.still, self.box = size, rx, chrome, width, still, box


PIECES = {
    "hero": Piece((1200, 480), 14, hero_chrome, 1500, 1.9),
    **{k: Piece((CARD_W, CARD_H), 12, card_chrome(k), 800, 2.0, box=(0, 0, CARD_W, VIS_H, (12, 12, 0, 0)))
       for k in CARDS},
    "coolevolve": Piece((1200, 300), 14, strip_chrome, 1500, 2.0),
    "motionforge": Piece((MF_W, MF_H), 14, motionforge_chrome, 1500, 0.7, box=(*MF_BOX, (9, 9, 9, 9))),
    "footer": Piece((1200, 230), 14, footer_chrome, 1500, 2.2),
}


# ── compositing ──────────────────────────────────────────────────────────────

def _raster(svg: SVG, width: int) -> Image.Image:
    png = subprocess.run(["rsvg-convert", "-w", str(width), "-f", "png"],
                         input=svg.render().encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA")


def _corners(size: tuple[int, int], radius: float, corners=(1, 1, 1, 1)) -> Image.Image:
    """Alpha mask with rounded corners, drawn 4× larger and reduced so the edge is smooth."""
    big = Image.new("L", (size[0] * 4, size[1] * 4), 0)
    ImageDraw.Draw(big).rounded_rectangle([0, 0, big.width - 1, big.height - 1], radius=max(1, radius * 4),
                                          fill=255, corners=tuple(bool(c) for c in corners))
    return big.resize(size, Image.LANCZOS)


def _frames(dirs: list[Path]) -> list[Path]:
    files: list[Path] = []
    for d in dirs:
        found = sorted(d.glob("*.png"), key=lambda p: int("".join(ch for ch in p.stem if ch.isdigit()) or 0))
        if not found:
            raise SystemExit(f"No PNG frames in {d}")
        files += found
    return files


def compose(name: str, dirs: list[Path], fps: float, quality: int, method: int = 4,
            minimize: bool = True, width: int | None = None) -> None:
    piece = PIECES[name]
    w, h = piece.size
    width = width or piece.width
    k = width / w
    out_h = round(h * k)
    files = _frames(dirs)
    card = _corners((width, out_h), piece.rx * k)
    under = Image.new("RGBA", (width, out_h), BG)
    if piece.box:
        bx, by, bw, bh, radii = piece.box
        box = (round(bx * k), round(by * k), round(bw * k), round(bh * k))
        box_mask = _corners(box[2:], max(radii) * k, tuple(1 if r else 0 for r in radii))
    cache: dict[tuple, Image.Image] = {}
    out: list[Image.Image] = []
    for i, file in enumerate(files):
        t = i / fps
        key, svg = piece.chrome(t)
        if key not in cache:
            cache[key] = _raster(svg, width)
        frame = Image.open(file).convert("RGBA")
        if piece.box:
            canvas = under.copy()
            canvas.paste(frame.resize(box[2:], Image.LANCZOS), box[:2], box_mask)
        else:
            canvas = frame.resize((width, out_h), Image.LANCZOS)
        canvas.alpha_composite(cache[key])
        canvas.putalpha(card)
        out.append(canvas)
    OUT.mkdir(parents=True, exist_ok=True)
    webp = OUT / f"{name}.webp"
    out[0].save(webp, save_all=True, append_images=out[1:], duration=round(1000 / fps), loop=0,
                quality=quality, method=method, minimize_size=minimize, allow_mixed=False)
    still = out[min(len(out) - 1, round(piece.still * fps))]
    still.save(OUT / f"{name}-still.webp", quality=82, method=6)
    print(f"{webp.name}: {len(out)} frames, {width}×{out_h}, {webp.stat().st_size / 1e6:.2f} MB")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name", choices=sorted(PIECES))
    ap.add_argument("--frames", type=Path, action="append", required=True,
                    help="folder of PNG frames; repeat it to chain several (the Motion Forge reel)")
    ap.add_argument("--width", type=int, default=None, help="output width in px (default per piece)")
    ap.add_argument("--fps", type=float, default=20)
    ap.add_argument("--quality", type=int, default=74)
    ap.add_argument("--method", type=int, default=4, help="WebP effort, 0-6")
    ap.add_argument("--quick", action="store_true", help="skip the size minimisation")
    a = ap.parse_args()
    compose(a.name, a.frames, a.fps, a.quality, a.method, not a.quick, a.width)


if __name__ == "__main__":
    main()
