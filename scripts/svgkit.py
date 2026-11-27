"""Tiny SVG toolkit for the profile cards.

Text is shaped with HarfBuzz and converted to glyph outlines, so every card
renders with the same typography on any device: GitHub serves README images
as <img>, where web fonts can't load.
"""
from __future__ import annotations

import io
from pathlib import Path
from xml.sax.saxutils import escape

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FONT_DIR = Path(__file__).parent / "fonts"

# ── palette ────────────────────────────────────────────────────────────────
BG = "#070B12"       # card background
PANEL = "#0C131D"    # raised panel
LINE = "#1B2735"     # hairlines, borders
GRID = "#122030"     # dot grid
INK = "#E8EEF4"      # primary text
INK2 = "#A7B4C2"     # secondary text (≈ 9:1 on BG)
DIM = "#7F8E9E"      # labels (≈ 5.9:1 on BG)
CYAN = "#3FD0E0"     # signal / dominant accent
ORANGE = "#FF6A2B"   # heat / secondary accent
CYAN_D = "#164B55"   # cyan, dimmed
ORANGE_D = "#5A2614" # orange, dimmed


def _luminance(hex_color: str) -> float:
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


class Font:
    def __init__(self, key: str, filename: str):
        self.key = key
        src = TTFont(FONT_DIR / filename)
        src.flavor = None
        buf = io.BytesIO()
        src.save(buf)
        data = buf.getvalue()
        self.tt = TTFont(io.BytesIO(data))
        self.upm = self.tt["head"].unitsPerEm
        self.glyphset = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.hb = hb.Font(hb.Face(data))
        self._paths: dict[str, str] = {}

    def shape(self, text: str):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        glyphs, x = [], 0
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            glyphs.append((info.codepoint, x + pos.x_offset, pos.y_offset))
            x += pos.x_advance
        return glyphs, x

    def path(self, gid: int) -> str:
        name = self.order[gid]
        if name not in self._paths:
            pen = SVGPathPen(self.glyphset, ntos=lambda v: f"{round(v)}")
            self.glyphset[name].draw(pen)
            self._paths[name] = pen.getCommands()
        return self._paths[name]

    def width(self, text: str, size: float, tracking: float = 0) -> float:
        glyphs, adv = self.shape(text)
        return adv * size / self.upm + tracking * max(len(glyphs) - 1, 0)


FONTS = {
    "display": Font("d", "chakra-petch-latin-700-normal.woff2"),
    "display6": Font("e", "chakra-petch-latin-600-normal.woff2"),
    "sans": Font("s", "ibm-plex-sans-latin-400-normal.woff2"),
    "sans5": Font("m", "ibm-plex-sans-latin-500-normal.woff2"),
    "sans6": Font("b", "ibm-plex-sans-latin-600-normal.woff2"),
    "mono": Font("c", "ibm-plex-mono-latin-400-normal.woff2"),
    "mono5": Font("k", "ibm-plex-mono-latin-500-normal.woff2"),
}


def f(v: float) -> str:
    """Compact number formatting."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class SVG:
    def __init__(self, w: int, h: int, title: str, desc: str = ""):
        self.w, self.h = w, h
        self.title, self.desc = title, desc
        self.css: list[str] = []
        self.defs: list[str] = []
        self.body: list[str] = []
        self._glyphs: dict[str, str] = {}
        self._uid = 0

    # ── plumbing ──
    def uid(self, prefix: str = "u") -> str:
        self._uid += 1
        return f"{prefix}{self._uid}"

    def add(self, *parts: str) -> None:
        self.body.extend(parts)

    def style(self, css: str) -> None:
        self.css.append(css)

    def _glyph(self, font: Font, gid: int) -> str | None:
        d = font.path(gid)
        if not d:
            return None
        ref = f"{font.key}{gid}"
        self._glyphs.setdefault(ref, d)
        return ref

    # ── text ──
    def text(self, s: str, x: float, y: float, font: str = "sans", size: float = 16,
             fill: str = INK, anchor: str = "start", tracking: float = 0,
             cls: str = "", glyph_cls=None, attrs: str = "") -> float:
        """Draw text as outlines. Returns the rendered width in px.

        glyph_cls(i) -> (class, style) lets callers stagger per-letter animations.
        """
        fo = FONTS[font]
        missing = [ch for ch in s if ord(ch) not in fo.tt.getBestCmap() and not ch.isspace()]
        if missing:
            raise ValueError(f"{font} has no glyph for {missing!r} in {s!r}")
        glyphs, adv = fo.shape(s)
        k = size / fo.upm
        tr = tracking / k
        width = adv * k + tracking * max(len(glyphs) - 1, 0)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        uses = []
        for i, (gid, gx, gy) in enumerate(glyphs):
            ref = self._glyph(fo, gid)
            if not ref:
                continue
            extra = ""
            if glyph_cls:
                c, st = glyph_cls(i)
                extra = (f' class="{c}"' if c else "") + (f' style="{st}"' if st else "")
            yy = f' y="{round(gy)}"' if gy else ""
            uses.append(f'<use href="#{ref}" x="{round(gx + tr * i)}"{yy}{extra}/>')
        c = f' class="{cls}"' if cls else ""
        self.add(f'<g{c} fill="{fill}" transform="translate({f(x)} {f(y)}) scale({k:.5f} {-k:.5f})"{attrs}>'
                 + "".join(uses) + "</g>")
        return width

    def wrap(self, s: str, font: str, size: float, max_w: float) -> list[str]:
        words, lines, cur = s.split(), [], ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if FONTS[font].width(trial, size) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def paragraph(self, s: str, x: float, y: float, max_w: float, font: str = "sans",
                  size: float = 16, leading: float = 1.45, fill: str = INK2, cls: str = "") -> float:
        lines = self.wrap(s, font, size, max_w)
        for i, line in enumerate(lines):
            self.text(line, x, y + i * size * leading, font, size, fill, cls=cls)
        return y + (len(lines) - 1) * size * leading

    def chip(self, label: str, x: float, y: float, size: float = 13, fg: str = INK2,
             stroke: str = LINE, fill: str = "none", font: str = "mono", pad: float = 10,
             h: float | None = None, rx: float = 3, anchor: str = "start") -> float:
        w = FONTS[font].width(label, size) + 2 * pad
        h = h or size * 2
        if anchor == "end":
            x -= w
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" '
                 f'fill="{fill}" stroke="{stroke}"/>')
        self.text(label, x + pad, y + h / 2 + size * 0.36, font, size, fg)
        return w

    # ── output ──
    def render(self) -> str:
        glyphs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self._glyphs.items())
        css = "\n".join(self.css)
        desc = f"<desc>{escape(self.desc)}</desc>" if self.desc else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="t">'
            f'<title id="t">{escape(self.title)}</title>{desc}'
            f"<style>{css}\n@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>"
            f"<defs>{glyphs}{''.join(self.defs)}</defs>"
            + "".join(self.body) + "</svg>"
        )

    def save(self, path: Path) -> None:
        path.write_text(self.render(), encoding="utf-8")


def arrow(svg: "SVG", x: float, y: float, size: float = 12, color: str = INK2,
          direction: str = "right", width: float = 1.8) -> None:
    """Line arrow drawn as a path (the subset fonts have no arrow glyphs)."""
    h = size / 2
    if direction == "right":
        d = f"M{f(x)} {f(y)}H{f(x + size)}M{f(x + size - h * .8)} {f(y - h * .8)}L{f(x + size)} {f(y)}L{f(x + size - h * .8)} {f(y + h * .8)}"
    else:  # north-east
        d = f"M{f(x)} {f(y + size)}L{f(x + size)} {f(y)}M{f(x + size * .35)} {f(y)}H{f(x + size)}V{f(y + size * .65)}"
    svg.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def tile_frame(svg: "SVG", label: str, right: str = "", accent: str = ORANGE, rx: float = 12) -> None:
    """Common header for tiles and cards: square + label, optional right note, hairline."""
    card_frame(svg, rx=rx, grid=False)
    svg.add(f'<rect x="32" y="33" width="9" height="9" fill="{accent}"/>')
    svg.text(label, 52, 43, "mono5", 16, INK2)
    if right:
        svg.text(right, svg.w - 32, 43, "mono", 15, DIM, anchor="end")
    svg.add(f'<path d="M32 62H{svg.w - 32}" stroke="{LINE}"/>')


def card_frame(svg: SVG, rx: float = 14, grid: bool = True, grid_mask: str | None = None) -> None:
    """Dark card with a hairline border and an optional dot grid."""
    w, h = svg.w, svg.h
    svg.add(f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="{BG}" stroke="{LINE}"/>')
    if grid:
        pid = svg.uid("dots")
        svg.defs.append(f'<pattern id="{pid}" width="22" height="22" patternUnits="userSpaceOnUse">'
                        f'<circle cx="11" cy="11" r="1" fill="{GRID}"/></pattern>')
        m = f' mask="url(#{grid_mask})"' if grid_mask else ""
        svg.add(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}" fill="url(#{pid})"{m}/>')


def corner_marks(svg: SVG, x: float, y: float, w: float, h: float, l: float = 10, color: str = DIM) -> None:
    """Registration marks at the corners of a box (instrument-panel detail)."""
    d = (f"M{f(x)} {f(y + l)}V{f(y)}H{f(x + l)}"
         f"M{f(x + w - l)} {f(y)}H{f(x + w)}V{f(y + l)}"
         f"M{f(x + w)} {f(y + h - l)}V{f(y + h)}H{f(x + w - l)}"
         f"M{f(x + l)} {f(y + h)}H{f(x)}V{f(y + h - l)}")
    svg.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.2"/>')


if __name__ == "__main__":
    for name, col in [("INK2", INK2), ("DIM", DIM), ("CYAN", CYAN), ("ORANGE", ORANGE)]:
        print(name, round(contrast(col, BG), 2))
