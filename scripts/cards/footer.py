"""Footer (contact) and section headings."""
import math

from svgkit import (BG, CYAN, DIM, INK, INK2, LINE, ORANGE, SVG, FONTS, arrow, card_frame, f)

W = 1200


def footer() -> SVG:
    H = 230
    s = SVG(W, H, "Open to internships in 2027 — AI, automation and data. Contact on LinkedIn: in/carloslopezparga.")
    card_frame(s, grid=False)
    s.defs.append('<clipPath id="fc"><rect x="1" y="1" width="1198" height="228" rx="13"/></clipPath>')
    # oscilloscope trace: two periods drawn twice the width, slid sideways
    def wave(amp, k1, k2, ph, y0):
        pts = []
        for i in range(0, 2 * W + 1, 6):
            x = i
            y = y0 + amp * (math.sin(x / W * 2 * math.pi * k1 + ph) * .7 + math.sin(x / W * 2 * math.pi * k2) * .3)
            pts.append(f"{x} {f(y)}")
        return "M" + "L".join(pts)
    s.style(".wv{animation:wv 12s linear infinite}@keyframes wv{to{transform:translateX(-1200px)}}"
            ".wv2{animation-duration:18s}")
    s.add('<g clip-path="url(#fc)">'
          f'<path class="wv" d="{wave(22, 3, 7, 0, 176)}" fill="none" stroke="{CYAN}" stroke-opacity=".55" stroke-width="2"/>'
          f'<path class="wv wv2" d="{wave(14, 2, 5, 1.3, 186)}" fill="none" stroke="{ORANGE}" stroke-opacity=".45" stroke-width="1.6"/>'
          "</g>")
    s.add(f'<rect x="40" y="56" width="10" height="10" fill="{ORANGE}"/>')
    s.text("Open to internships in 2027", 62, 72, "display6", 40, INK)
    s.text("AI, automation and data · happy to talk", 64, 112, "sans", 20, INK2)
    # button
    bw, bh = 286, 64
    bx, by = W - 40 - bw, 46
    s.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{CYAN}"/>')
    s.text("LinkedIn", bx + 24, by + 30, "sans6", 22, BG)
    s.text("in/carloslopezparga", bx + 24, by + 50, "mono", 14, "#08343A")
    arrow(s, bx + bw - 42, by + 22, 20, BG, "ne", 2.6)
    return s


def heading(text: str, note: str, theme: str) -> SVG:
    """Transparent section heading; one file per GitHub theme (served with <picture>)."""
    ink, dim, line = (INK, "#8B98A6", "#2A3A4C") if theme == "dark" else ("#0D1117", "#57606A", "#D0D7DE")
    H = 72
    s = SVG(W, H, text)
    s.add(f'<rect x="4" y="27" width="12" height="12" fill="{ORANGE}"/>')
    w = s.text(text.upper(), 30, 46, "display6", 32, ink, tracking=1.5)
    s.add(f'<path d="M{f(48 + w)} 34H{f(W - 24 - FONTS["mono"].width(note, 15) - 20)}" stroke="{line}"/>')
    s.text(note, W - 4, 40, "mono", 15, dim, anchor="end")
    return s


def build(today=None):
    # The footer is an animated card now (scripts/motion.py): only the headings are drawn here.
    out = {}
    # "Motion lab" is out of the page for now; its heading files stay in assets/.
    for key, text, note in [("now", "Right now", "01"), ("work", "Selected work", "02"),
                            ("stack", "Stack", "03")]:
        for theme in ("dark", "light"):
            out[f"section-{key}-{theme}"] = heading(text, note, theme)
    return out
