"""Turn the 3D loops rendered by Motion Forge into the animated cards of this page.

Motion Forge (github.com/carloslopezparga/motionforge, `npm run perfil`) renders
every loop twice, for GitHub's dark and light themes, as PNG sequences: the 3D
scene and the labels pinned to it. This script lays the card's own typography
on top (drawn with svgkit, so it matches the rest of the page), rounds the
corners and writes, for each theme:

    assets/3d/<card>-<theme>.webp         the animated card (loops forever)
    assets/3d/<card>-<theme>-still.webp   one frame, for visitors who prefer reduced motion

    python scripts/motion.py hero --frames ../motionforge/out/perfil --theme dark
    python scripts/motion.py all --frames ../motionforge/out/perfil

`--frames` is the folder that holds `<piece>-<theme>/` frame folders.
Needs Pillow and rsvg-convert (librsvg) besides scripts/requirements.txt.
"""
from __future__ import annotations

import argparse
import io
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Callable

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))

from svgkit import SVG, FONTS, arrow, f  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "assets" / "3d"
TODAY = date(2026, 12, 10)  # keep in step with PERFIL_TODAY in Motion Forge (src/perfil/data.ts)


# ── themes ───────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class Theme:
    name: str
    bg: str          # the 3D set's background, and the colour of scrims over it
    panel: str       # solid panels (the text half of a project card)
    line: str
    ink: str
    ink2: str
    dim: str
    cyan: str
    orange: str
    on_button: str   # text on the contact button
    on_button2: str
    accents: dict = field(default_factory=dict)


DARK = Theme("dark", bg="#070B12", panel="#070B12", line="#1B2735", ink="#E8EEF4", ink2="#A7B4C2",
             dim="#7F8E9E", cyan="#3FD0E0", orange="#FF6A2B", on_button="#070B12", on_button2="#08343A",
             accents={"jobhunt": "#A08CFF", "quant": "#3FB950", "oleacarb": "#B7CF54", "portfolio": "#4F8BFF",
                      "motion": "#FF5FA2", "cool": "#69C9FF"})
LIGHT = Theme("light", bg="#F6F8FA", panel="#FFFFFF", line="#D0D7DE", ink="#1F2328", ink2="#424A53",
              dim="#6E7781", cyan="#0E97A6", orange="#E4521B", on_button="#FFFFFF", on_button2="#DDF6F8",
              accents={"jobhunt": "#7A5CF0", "quant": "#1F883D", "oleacarb": "#6E8A1F", "portfolio": "#2F6FE0",
                       "motion": "#D63384", "cool": "#1F86C7"})
THEMES = {"dark": DARK, "light": LIGHT}


# ── shared bits ──────────────────────────────────────────────────────────────

def _border(s: SVG, th: Theme, rx: float) -> None:
    s.add(f'<rect x="0.5" y="0.5" width="{s.w - 1}" height="{s.h - 1}" rx="{rx}" fill="none" stroke="{th.line}"/>')


def _header(s: SVG, th: Theme, label: str, right: str = "", accent: str | None = None, x0: float = 32,
            y: float = 43, link: bool = False) -> None:
    s.add(f'<rect x="{x0}" y="{y - 10}" width="9" height="9" fill="{accent or th.cyan}"/>')
    s.text(label, x0 + 20, y, "mono5", 16, th.ink2)
    if link:
        s.text(right, s.w - x0 - 20, y + 1, "mono5", 15, th.ink2, anchor="end")
        arrow(s, s.w - x0 - 12, y - 11, 12, th.ink2, "ne", 1.8)
    elif right:
        s.text(right, s.w - x0, y, "mono", 15, th.dim, anchor="end")
    s.add(f'<path d="M{x0} {y + 19}H{s.w - x0}" stroke="{th.line}"/>')


def _scrim_top(s: SVG, th: Theme, h: float, rx: float, strength: float = 0.86) -> None:
    sid = s.uid("st")
    s.defs.append(f'<linearGradient id="{sid}" x1="0" y1="0" x2="0" y2="1">'
                  f'<stop offset="0" stop-color="{th.bg}" stop-opacity="{strength}"/>'
                  f'<stop offset=".7" stop-color="{th.bg}" stop-opacity="{strength * 0.55}"/>'
                  f'<stop offset="1" stop-color="{th.bg}" stop-opacity="0"/></linearGradient>')
    s.add(f'<rect x="0" y="0" width="{s.w}" height="{h}" rx="{rx}" fill="url(#{sid})"/>')


def _scrim_left(s: SVG, th: Theme, until: float, rx: float, strength: float = 0.85,
                bottom: float | None = None) -> None:
    """Darkens (or whitens) the left of the card under its text. With `bottom`, the scrim fades
    out vertically from there, so a 3D band across the foot of the card keeps its full light."""
    sid = s.uid("sl")
    s.defs.append(f'<linearGradient id="{sid}" x1="0" x2="1"><stop offset="0" stop-color="{th.bg}" stop-opacity="{strength}"/>'
                  f'<stop offset="{until * 0.7:.2f}" stop-color="{th.bg}" stop-opacity="{strength * 0.7:.2f}"/>'
                  f'<stop offset="{until:.2f}" stop-color="{th.bg}" stop-opacity="0"/></linearGradient>')
    mask = ""
    if bottom is not None:
        mid, gid = s.uid("sm"), s.uid("sg")
        s.defs.append(f'<linearGradient id="{gid}" x1="0" x2="0" y1="0" y2="1">'
                      f'<stop offset="{bottom - 0.08:.2f}" stop-color="#fff"/>'
                      f'<stop offset="{bottom + 0.04:.2f}" stop-color="#000"/></linearGradient>'
                      f'<mask id="{mid}"><rect width="{s.w}" height="{s.h}" fill="url(#{gid})"/></mask>')
        mask = f' mask="url(#{mid})"'
    s.add(f'<rect width="{s.w}" height="{s.h}" rx="{rx}" fill="url(#{sid})"{mask}/>')


def _chips(s: SVG, th: Theme, tags: list[str], x: float, y: float, size: float = 14, h: float = 28,
           max_x: float | None = None, color: str | None = None) -> float:
    x0 = x
    for tag in tags:
        w = FONTS["mono"].width(tag, size) + 20
        if max_x and x + w > max_x:
            x, y = x0, y + h + 8
        x += s.chip(tag, x, y, size, color or th.ink2, stroke=th.line, fill=th.panel, h=h) + 8
    return y


# ── hero ─────────────────────────────────────────────────────────────────────

TAGLINES = ["building AI agents & automations", "turning manual work into software",
            "statistics × code × engineering"]
HERO_LOOP = 9.0


def _tagline_state(t: float) -> tuple[int, int, bool]:
    seg = HERO_LOOP / len(TAGLINES)
    k = min(int(t // seg), len(TAGLINES) - 1)
    local = t - k * seg
    n = len(TAGLINES[k])
    typing, hold, erase = 1.25, 2.45, 0.35
    if local < typing:
        return k, int(n * local / typing), True
    if local < hold:
        return k, n, int((local - typing) / 0.4) % 2 == 0
    if local < hold + erase:
        return k, int(n * (1 - (local - hold) / erase)), True
    return k, 0, True


def hero(th: Theme, t: float):
    k, chars, cursor = _tagline_state(t)
    s = SVG(1200, 480, "hero")
    _scrim_left(s, th, 0.62, 14, 0.8)
    s.add(f'<rect x="40" y="31" width="8" height="8" fill="{th.orange}"/>')
    s.text("carloslopezparga", 58, 40, "mono5", 14, th.ink2)
    s.text("fig. 01 — forward pass, rendered in 3D", 1160, 40, "mono", 14, th.dim, anchor="end")
    s.add(f'<path d="M40 60H1160" stroke="{th.line}"/>')
    s.text("Carlos", 52, 160, "display", 88, th.ink)
    w2 = s.text("López Parga", 52, 248, "display", 88, th.ink)
    s.add(f'<rect x="{f(52 + w2 + 10)}" y="227" width="15" height="15" fill="{th.orange}"/>')
    s.text("Industrial Technologies Engineering · ETSII-UPM", 54, 300, "sans5", 22, th.ink2)
    ty, x0 = 358, 82
    s.text(">", 54, ty, "mono5", 22, th.orange)
    typed = TAGLINES[k][:chars]
    w = s.text(typed, x0, ty, "mono", 22, th.cyan) if typed else 0.0
    if cursor:
        s.add(f'<rect x="{f(x0 + w + 2)}" y="{ty - 20}" width="11" height="25" fill="{th.cyan}" opacity=".85"/>')
    _chips(s, th, ["Tech Ops Intern @ PropHero", "Intelligent Systems", "Madrid, ES"], 54, 398, h=28)
    _border(s, th, 14)
    return ("hero", k, chars, cursor), s


# ── right now ────────────────────────────────────────────────────────────────

def _degree_pct() -> int:
    start, end = date(2023, 9, 1), date(2028, 6, 30)
    return round(max(0, min(1, (TODAY - start).days / (end - start).days)) * 100)


NOW = {
    "nowRole": ("role", "now", "Tech Ops Intern", "PropHero · since November 2026", "cyan"),
    "nowDegree": ("degree", f"{_degree_pct()}% complete", "Industrial Technologies",
                  "Engineering · ETSII-UPM · Intelligent Systems", "cyan"),
    "nowLearning": ("learning", "2026–27", "CS50", "Harvard's Python, SQL and AI courses", "cyan"),
    "nowHonours": ("honours", "top grade ×2", "Matrícula de Honor",
                   "Statistics · Design of Experiments & Regression", "orange"),
}


def now_card(key: str):
    label, note, title, sub, accent = NOW[key]

    def build(th: Theme, t: float):
        s = SVG(600, 304, title)
        _scrim_top(s, th, 190, 12)
        color = th.cyan if accent == "cyan" else th.orange
        if note == "now":
            _header(s, th, label, "", color)
            s.add(f'<circle cx="{600 - 72}" cy="38" r="4" fill="{th.cyan}"/>')
            s.text("now", 600 - 32, 43, "mono", 15, th.cyan, anchor="end")
        else:
            _header(s, th, label, note, color)
        s.text(title, 32, 116, "display6", 38, th.ink)
        s.text(sub, 32, 152, "sans", 20, th.ink2)
        _border(s, th, 12)
        return (key,), s

    return build


# ── Cool Evolve: strip and card ──────────────────────────────────────────────

def cool_strip(th: Theme, t: float):
    s = SVG(1200, 300, "Cool Evolve data hall")
    _scrim_left(s, th, 0.56, 14, 0.86)
    s.add(f'<rect x="40" y="31" width="8" height="8" fill="{th.accents["cool"]}"/>')
    s.text("fig. 02 — first mission", 58, 40, "mono5", 14, th.ink2)
    s.add(f'<path d="M40 60H500" stroke="{th.line}"/>')
    s.text("Cold air in, hot air out.", 40, 134, "display6", 36, th.ink)
    s.paragraph("The agent rewrites the controller that drives the fans and chillers, and keeps the "
                "version that runs this loop on the least energy.", 42, 176, 470, "sans", 19, 1.45, th.ink2)
    _border(s, th, 14)
    return ("strip",), s


def cool_card(th: Theme, t: float):
    s = SVG(1200, 630, "Cool Evolve")
    _scrim_left(s, th, 0.5, 14, 0.82, bottom=0.7)
    _header(s, th, "building now", "final-year thesis · ETSII-UPM", th.orange, x0=40)
    s.text("Cool Evolve", 40, 158, "display", 74, th.ink)
    y = s.paragraph("An AI agent that discovers industrial control algorithms.", 42, 210, 500, "sans5", 27, 1.3,
                    th.ink)
    y = s.paragraph("First mission: cooling the infrastructure of AI. The output is readable, auditable "
                    "controller code, not an opaque network.", 42, y + 52, 500, "sans", 20, 1.45, th.ink2)
    y = _chips(s, th, ["Python", "LLM-guided evolution", "Sinergym + EnergyPlus"], 42, y + 30, h=30)
    s.chip("phase F1 · in development", 42, y + 38, 14, th.orange, stroke=th.orange, fill=th.panel, h=30)
    s.text(f"from the project README · today: {TODAY.strftime('%b %Y')}", 1160, 446, "mono", 13, th.dim,
           anchor="end")
    _border(s, th, 14)
    return ("coolcard",), s


# ── project cards ────────────────────────────────────────────────────────────

CARD_W, CARD_H, VIS_H = 600, 440, 236
CARDS = {
    "jobhunt": dict(kicker="python cli · telegram bot", note="repo", title="Job Hunt Copilot",
                    blurb="Finds internships on Greenhouse, Lever and Ashby, scores each one against my profile "
                          "and drafts the application. It never applies on its own.",
                    tags=["Python", "SQLite", "Jinja2", "pytest", "Telegram"]),
    "oleacarb": dict(kicker="team project · web", note="live site", title="Oleacarb", dark_visual=True,
                     blurb="Site for our plant design that turns olive pits into hard carbon for sodium-ion "
                           "batteries: live process diagram, 3D plant and a Monte Carlo simulator.",
                     tags=["Astro", "Svelte", "d3", "three.js", "Playwright"]),
    "quant": dict(kicker="quant research · paper trading", note="repo", title="Quant Vol Stack",
                  blurb="Prices Polymarket's 5- and 15-minute Bitcoin Up/Down markets: HAR volatility and a "
                        "Student-t give P(Up), and a fake-money simulator trades the edge after fees.",
                  tags=["Python", "HAR", "Student-t", "WebSockets", "pytest"]),
    "portfolio": dict(kicker="personal site · wip", note="repo", title="Portfolio",
                      blurb="Bilingual personal site with an interactive point cloud and an AI agent that "
                            "answers questions about my work. Work in progress.",
                      tags=["Next.js", "three.js", "Claude API", "TypeScript"]),
}


def project_card(name: str):
    c = CARDS[name]

    def build(th: Theme, t: float):
        accent = th.accents[name]
        # A visual that is dark in both themes (Oleacarb's night film) keeps the dark header over it.
        vt = DARK if c.get("dark_visual") else th
        s = SVG(CARD_W, CARD_H, c["title"])
        _scrim_top(s, vt, 62, 11, 0.8)
        s.add(f'<rect x="28" y="28" width="8" height="8" fill="{accent}"/>')
        s.text(c["kicker"], 44, 37, "mono", 14, vt.ink2)
        if c.get("link", True):
            s.text(c["note"], CARD_W - 50, 38, "mono5", 14, vt.ink2, anchor="end")
            arrow(s, CARD_W - 40, 27, 12, vt.ink2, "ne", 1.8)
        else:
            s.text(c["note"], CARD_W - 28, 38, "mono5", 14, vt.dim, anchor="end")
        s.add(f'<path d="M1 {VIS_H}H{CARD_W - 1}V{CARD_H - 12}A11 11 0 0 1 {CARD_W - 12} {CARD_H - 1}'
              f'H12A11 11 0 0 1 1 {CARD_H - 12}Z" fill="{th.panel}"/>')
        s.add(f'<path d="M1 {VIS_H}H{CARD_W - 1}" stroke="{th.line}"/>')
        s.add(f'<path d="M28 {VIS_H}H140" stroke="{accent}" stroke-width="2"/>')
        s.text(c["title"], 28, 290, "display", 38, th.ink)
        s.paragraph(c["blurb"], 28, 326, CARD_W - 56, "sans", 18, 1.42, th.ink2)
        _chips(s, th, c["tags"], 28, 392, h=28)
        _border(s, th, 12)
        return (name,), s

    return build


# ── motion lab, stack, footer ────────────────────────────────────────────────

FORMATS = ["Reveal", "Product", "Data city", "Exploded view", "Sketch to object", "Miniature"]
BEAT = 1.5


def motion_lab(th: Theme, t: float):
    k = min(int(t // BEAT), len(FORMATS) - 1)
    accent = th.accents["motion"]
    s = SVG(1200, 470, "Motion Forge")
    _scrim_left(s, th, 0.5, 14, 0.85)
    _header(s, th, "motion lab · open-source template", "repo", accent, x0=40, link=True)
    s.text("Motion Forge", 40, 150, "display", 60, th.ink)
    y = s.paragraph("3D motion graphics that run on the web and render to video from one GSAP timeline "
                    "per scene. Every animated card on this page was rendered with it.",
                    42, 196, 470, "sans", 19, 1.45, th.ink2)
    s.text("formats", 42, y + 50, "mono", 13, th.dim)
    x, row = 42, y + 64
    for i, name in enumerate(FORMATS):
        w = FONTS["mono5"].width(name, 14) + 20
        if x + w > 512:
            x, row = 42, row + 38
        on = i == k
        x += s.chip(name, x, row, 14, th.panel if on else th.ink2, stroke=accent if on else th.line,
                    fill=accent if on else th.panel, font="mono5", h=28) + 8
    _chips(s, th, ["React Three Fiber", "GSAP", "Remotion", "Next.js"], 42, 470 - 48, 13, 26, color=th.dim)
    _border(s, th, 14)
    return ("motion", k), s


def stack_card(th: Theme, t: float):
    s = SVG(1200, 664, "Stack")
    _scrim_top(s, th, 110, 14, 0.8)
    _header(s, th, "stack", "tools wired to the projects that use them", th.cyan, x0=32)
    for x, lab, anchor in [(236, "languages & AI", "end"), (600, "projects", "middle"),
                           (930, "frameworks & tooling", "start")]:
        s.text(lab, x, 94, "mono", 13, th.dim, anchor=anchor)
    _border(s, th, 14)
    return ("stack",), s


def footer(th: Theme, t: float):
    W = 1200
    s = SVG(W, 230, "footer")
    s.add(f'<rect x="40" y="56" width="10" height="10" fill="{th.orange}"/>')
    s.text("Open to internships in 2027", 62, 72, "display6", 40, th.ink)
    s.text("AI, automation and data · happy to talk", 64, 112, "sans", 20, th.ink2)
    bw, bh = 286, 64
    bx, by = W - 40 - bw, 46
    s.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{th.cyan}"/>')
    s.text("LinkedIn", bx + 24, by + 30, "sans6", 22, th.on_button)
    s.text("in/carloslopezparga", bx + 24, by + 50, "mono", 14, th.on_button2)
    arrow(s, bx + bw - 42, by + 22, 20, th.on_button, "ne", 2.6)
    _border(s, th, 14)
    return ("footer",), s


# ── pieces ───────────────────────────────────────────────────────────────────

@dataclass
class Piece:
    frames: str                        # frame folder name in Motion Forge's out/perfil (theme appended)
    size: tuple[int, int]
    rx: float
    chrome: Callable[[Theme, float], tuple]
    width: int
    still: float
    box: tuple | None = None           # where the frames go, if not the whole card
    themed_frames: bool = True         # False: the same frames for both themes (a film)


PROJECT_BOX = (0, 0, CARD_W, VIS_H, (12, 12, 0, 0))
PIECES: dict[str, Piece] = {
    "hero": Piece("hero", (1200, 480), 14, hero, 1600, 1.9),
    "now-role": Piece("nowRole", (600, 304), 12, now_card("nowRole"), 800, 2.0),
    "now-degree": Piece("nowDegree", (600, 304), 12, now_card("nowDegree"), 800, 2.0),
    "now-learning": Piece("nowLearning", (600, 304), 12, now_card("nowLearning"), 800, 2.0),
    "now-honours": Piece("nowHonours", (600, 304), 12, now_card("nowHonours"), 800, 2.0),
    "coolevolve": Piece("coolEvolve", (1200, 300), 14, cool_strip, 1600, 2.0),
    "coolcard": Piece("coolCard", (1200, 630), 14, cool_card, 1600, 2.0),
    "jobhunt": Piece("jobHunt", (CARD_W, CARD_H), 12, project_card("jobhunt"), 800, 2.0, box=PROJECT_BOX),
    "oleacarb": Piece("oleacarb", (CARD_W, CARD_H), 12, project_card("oleacarb"), 800, 3.0, box=PROJECT_BOX,
                      themed_frames=False),
    "quant": Piece("quant", (CARD_W, CARD_H), 12, project_card("quant"), 800, 2.0, box=PROJECT_BOX),
    "portfolio": Piece("portfolio", (CARD_W, CARD_H), 12, project_card("portfolio"), 800, 2.0, box=PROJECT_BOX),
    "motionforge": Piece("motionLab", (1200, 470), 14, motion_lab, 1600, 2.2),
    "stack": Piece("stack", (1200, 664), 14, stack_card, 1600, 2.0),
    "footer": Piece("signal", (1200, 230), 14, footer, 1600, 2.2),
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


def _frames(folder: Path) -> list[Path]:
    found = sorted(folder.glob("*.png"), key=lambda p: int("".join(ch for ch in p.stem if ch.isdigit()) or 0))
    if not found:
        raise SystemExit(f"No PNG frames in {folder}")
    return found


def compose(name: str, root: Path, th: Theme, fps: float, quality: int, method: int = 4) -> None:
    piece = PIECES[name]
    folder = root / (f"{piece.frames}-{th.name}" if piece.themed_frames else piece.frames)
    w, h = piece.size
    k = piece.width / w
    out_w, out_h = piece.width, round(h * k)
    card = _corners((out_w, out_h), piece.rx * k)
    under = Image.new("RGBA", (out_w, out_h), th.panel)
    if piece.box:
        bx, by, bw, bh, radii = piece.box
        box = (round(bx * k), round(by * k), round(bw * k), round(bh * k))
        box_mask = _corners(box[2:], max(radii) * k, tuple(1 if r else 0 for r in radii))
    cache: dict[tuple, Image.Image] = {}
    frames: list[Image.Image] = []
    for i, file in enumerate(_frames(folder)):
        key, svg = piece.chrome(th, i / fps)
        if key not in cache:
            cache[key] = _raster(svg, out_w)
        frame = Image.open(file).convert("RGBA")
        if piece.box:
            canvas = under.copy()
            canvas.paste(frame.resize(box[2:], Image.LANCZOS), box[:2], box_mask)
        else:
            canvas = frame.resize((out_w, out_h), Image.LANCZOS)
        canvas.alpha_composite(cache[key])
        canvas.putalpha(card)
        frames.append(canvas)
    OUT.mkdir(parents=True, exist_ok=True)
    webp = OUT / f"{name}-{th.name}.webp"
    frames[0].save(webp, save_all=True, append_images=frames[1:], duration=round(1000 / fps), loop=0,
                   quality=quality, method=method, minimize_size=True, allow_mixed=False)
    frames[min(len(frames) - 1, round(piece.still * fps))].save(OUT / f"{name}-{th.name}-still.webp",
                                                                 quality=86, method=6)
    print(f"{webp.name}: {len(frames)} frames, {out_w}×{out_h}, {webp.stat().st_size / 1e6:.2f} MB")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name", choices=["all", *PIECES])
    ap.add_argument("--frames", type=Path, required=True, help="Motion Forge's out/perfil folder")
    ap.add_argument("--theme", choices=["dark", "light", "both"], default="both")
    ap.add_argument("--fps", type=float, default=20)
    ap.add_argument("--quality", type=int, default=82)
    ap.add_argument("--method", type=int, default=4, help="WebP effort, 0-6")
    a = ap.parse_args()
    names = list(PIECES) if a.name == "all" else [a.name]
    themes = ["dark", "light"] if a.theme == "both" else [a.theme]
    for name in names:
        for theme in themes:
            compose(name, a.frames, THEMES[theme], a.fps, a.quality, a.method)


if __name__ == "__main__":
    main()
