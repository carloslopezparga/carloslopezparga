"""The flow diagrams of the READMEs: SVG, one layout for a computer and one for a phone, in GitHub's two themes.

    python scripts/diagrams.py job-hunt-copilot ../job-hunt-copilot/docs/readme

Why not Mermaid: on a phone GitHub shrinks its diagrams until the letters are 3 to 6 px and leaves its zoom buttons
on top of them. An SVG in a <picture> is the right size in both, and a screen reader gets the alternative text.
Standard library only. Orange is what goes in, cyan is what comes out, as in the 3D scenes.
"""
from __future__ import annotations

import sys
from html import escape
from pathlib import Path

THEMES = {
    "dark": {"box": "#151b23", "line": "#3d444d", "text": "#f0f6fc", "soft": "#9198a1", "arrow": "#9198a1", "page": "#0d1117",
             "in": "#ff6a2b", "out": "#3fd0e0"},
    "light": {"box": "#f6f8fa", "line": "#d1d9e0", "text": "#1f2328", "soft": "#59636e", "arrow": "#59636e", "page": "#ffffff",
              "in": "#e8551a", "out": "#1598a8"},
}
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# box: x, y, width, height, title, second line, kind ("in", "out" or "")
# arrow: points, label, where the label goes, and "both" for two heads
DIAGRAMS = {
    "job-hunt-copilot": {
        "wide": (830, 262, [
            (4, 104, 184, 62, "Job boards", "Greenhouse, Lever, Ashby", "in"),
            (228, 104, 166, 62, "Tracker", "SQLite", ""),
            (228, 6, 166, 56, "Score", "0 to 100, and why", ""),
            (442, 104, 166, 62, "Drafts", "CV, letter, note", ""),
            (656, 104, 170, 62, "You", "review, decide, apply", "out"),
        ], [
            ([(188, 135), (228, 135)], "", None, ""),
            ([(311, 62), (311, 104)], "", None, "both"),
            ([(394, 135), (442, 135)], "", None, ""),
            ([(608, 135), (656, 135)], "", None, ""),
            ([(741, 166), (741, 226), (311, 226), (311, 166)], "status and follow-ups", (526, 226), ""),
        ]),
        "tall": (324, 398, [
            (40, 4, 184, 60, "Job boards", "Greenhouse, Lever, Ashby", "in"),
            (40, 112, 184, 60, "Tracker", "SQLite", ""),
            (246, 112, 76, 60, "Score", "0 to 100", ""),
            (40, 220, 184, 60, "Drafts", "CV, letter, note", ""),
            (40, 328, 184, 60, "You", "review, decide, apply", "out"),
        ], [
            ([(132, 64), (132, 112)], "", None, ""),
            ([(224, 142), (246, 142)], "", None, "both"),
            ([(132, 172), (132, 220)], "", None, ""),
            ([(132, 280), (132, 328)], "", None, ""),
            ([(40, 358), (14, 358), (14, 142), (40, 142)], "status", (24, 304), ""),
        ]),
    },
    "handover-demo": {
        "wide": (830, 268, [
            (4, 92, 176, 62, "Four stages", "lead to offer", "in"),
            (238, 92, 166, 62, "Signing", "is everything in?", ""),
            (238, 206, 166, 56, "What is missing", "field by field", ""),
            (462, 92, 166, 62, "Renovations", "review the record", ""),
            (704, 92, 122, 62, "Done", "", "out"),
        ], [
            ([(180, 123), (238, 123)], "", None, ""),
            ([(296, 154), (296, 206)], "no", (296, 178), ""),
            ([(346, 206), (346, 154)], "", None, ""),
            ([(404, 123), (462, 123)], "yes", (430, 123), ""),
            ([(628, 123), (704, 123)], "accept", (662, 123), ""),
            ([(545, 92), (545, 34), (321, 34), (321, 92)], "return, with a reason", (433, 34), ""),
        ]),
        "tall": (324, 418, [
            (40, 4, 170, 60, "Four stages", "lead to offer", "in"),
            (40, 112, 170, 60, "Signing", "is everything in?", ""),
            (244, 96, 78, 92, "Missing", "field by field", ""),
            (40, 236, 170, 60, "Renovations", "review the record", ""),
            (40, 360, 170, 50, "Done", "", "out"),
        ], [
            ([(125, 64), (125, 112)], "", None, ""),
            ([(210, 128), (244, 128)], "no", (227, 114), ""),
            ([(244, 156), (210, 156)], "", None, ""),
            ([(125, 172), (125, 236)], "yes", (125, 202), ""),
            ([(125, 296), (125, 360)], "accept", (125, 326), ""),
            ([(40, 266), (14, 266), (14, 142), (40, 142)], "return", (26, 204), ""),
        ]),
    },
    "motionforge": {
        "wide": (830, 178, [
            (4, 56, 214, 66, "Scene", "its final pose, still", "in"),
            (290, 56, 230, 66, "Builder", "all the motion, on a timeline", ""),
            (606, 6, 220, 66, "Web", "GSAP plays the timeline", "out"),
            (606, 106, 220, 66, "Video", "Remotion asks for each frame", "out"),
        ], [
            ([(218, 89), (290, 89)], "", None, ""),
            ([(520, 89), (563, 89), (563, 39), (606, 39)], "", None, ""),
            ([(520, 89), (563, 89), (563, 139), (606, 139)], "", None, ""),
        ]),
        "tall": (324, 316, [
            (47, 4, 230, 60, "Scene", "its final pose, still", "in"),
            (47, 112, 230, 60, "Builder", "all the motion, on a timeline", ""),
            (4, 236, 152, 74, "Web", "GSAP plays it", "out"),
            (168, 236, 152, 74, "Video", "Remotion, by frame", "out"),
        ], [
            ([(162, 64), (162, 112)], "", None, ""),
            ([(162, 172), (162, 204), (80, 204), (80, 236)], "", None, ""),
            ([(162, 172), (162, 204), (244, 204), (244, 236)], "", None, ""),
        ]),
    },
}

# For the READMEs that have a Spanish version: every text of their diagram.
SPANISH = {
    "handover-demo": {
        "": "", "Four stages": "Cuatro etapas", "lead to offer": "de lead a oferta", "Signing": "Firma",
        "is everything in?": "¿está todo?", "What is missing": "Lo que falta", "Missing": "Falta",
        "field by field": "campo a campo", "Renovations": "Reformas", "review the record": "revisa la ficha",
        "Done": "Hecho", "no": "no", "yes": "sí", "accept": "acepta", "return": "devuelve",
        "return, with a reason": "devuelve, con el motivo",
    },
    "job-hunt-copilot": {
        "": "", "Job boards": "Portales", "Greenhouse, Lever, Ashby": "Greenhouse, Lever, Ashby", "Tracker": "Registro",
        "SQLite": "SQLite", "Score": "Nota", "0 to 100, and why": "de 0 a 100, y por qué", "0 to 100": "0 a 100",
        "Drafts": "Borradores", "CV, letter, note": "CV, carta y mensaje", "You": "Tú",
        "review, decide, apply": "revisas y envías", "status and follow-ups": "estado y seguimientos",
        "status": "estado",
    },
    "motionforge": {
        "": "", "Scene": "Escena", "its final pose, still": "en su pose final, quieta", "Builder": "Builder",
        "all the motion, on a timeline": "todo el movimiento, en una línea de tiempo", "Web": "Web",
        "GSAP plays the timeline": "GSAP recorre la línea", "GSAP plays it": "GSAP la recorre", "Video": "Vídeo",
        "Remotion asks for each frame": "Remotion pide cada fotograma", "Remotion, by frame": "Remotion, a fotogramas",
    },
}


def text_width(text: str, size: float) -> float:
    return len(text) * size * 0.53


def rounded(points: list[tuple[int, int]], r: int = 9) -> str:
    """A path with its corners rounded."""
    d = [f"M{points[0][0]} {points[0][1]}"]
    for before, corner, after in zip(points, points[1:], points[2:]):
        def towards(p):
            dx, dy = p[0] - corner[0], p[1] - corner[1]
            n = max(abs(dx), abs(dy))
            return f"{corner[0] + dx / n * r:g} {corner[1] + dy / n * r:g}"
        d.append(f"L{towards(before)}Q{corner[0]} {corner[1]} {towards(after)}")
    d.append(f"L{points[-1][0]} {points[-1][1]}")
    return "".join(d)


def head(tip: tuple[int, int], before: tuple[int, int], c: dict) -> str:
    dx, dy = (tip[0] > before[0]) - (tip[0] < before[0]), (tip[1] > before[1]) - (tip[1] < before[1])
    a, b = (tip[0] - 8 * dx - 4.5 * dy, tip[1] - 8 * dy - 4.5 * dx), (tip[0] - 8 * dx + 4.5 * dy, tip[1] - 8 * dy + 4.5 * dx)
    return f'<path d="M{tip[0]} {tip[1]}L{a[0]:g} {a[1]:g}L{b[0]:g} {b[1]:g}Z" fill="{c["arrow"]}"/>'


def draw(width: int, height: int, boxes: list, arrows: list, c: dict) -> str:
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
           f'font-family="{FONT}" text-anchor="middle">']
    for points, label, at, both in arrows:
        out.append(f'<path d="{rounded(points)}" fill="none" stroke="{c["arrow"]}" stroke-width="1.5"/>')
        out.append(head(points[-1], points[-2], c))
        if both:
            out.append(head(points[0], points[1], c))
    for points, label, at, _ in arrows:
        if label:
            w = text_width(label, 13) + 10
            out.append(f'<rect x="{at[0] - w / 2:g}" y="{at[1] - 10}" width="{w:g}" height="20" fill="{c["page"]}"/>'
                       f'<text x="{at[0]}" y="{at[1] + 4.5:g}" font-size="13" fill="{c["soft"]}">{escape(label)}</text>')
    for x, y, w, h, title, second, kind in boxes:
        mark = c[kind] if kind else c["line"]
        out.append(f'<rect x="{x + .75}" y="{y + .75}" width="{w - 1.5}" height="{h - 1.5}" rx="7" fill="{c["box"]}" '
                   f'stroke="{mark}" stroke-width="1.5"/>')
        size, lines = 13, [second] if second else []
        if second and text_width(second, size) > w - 14:          # two lines, broken where it is most even
            words = second.split()
            cut = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(" ".join(words[k:]))))
            lines = [" ".join(words[:cut]), " ".join(words[cut:])]
        for line in [title] + lines:
            if text_width(line, size) > w - 6:
                raise SystemExit(f"«{line}» does not fit in its box")
        middle = x + w / 2
        top = y + h / 2 - (len(lines) * 17) / 2 + 5
        out.append(f'<text x="{middle:g}" y="{top:g}" font-size="15" font-weight="600" fill="{c["text"]}">{escape(title)}</text>')
        for i, line in enumerate(lines):
            out.append(f'<text x="{middle:g}" y="{top + 18 + i * 16:g}" font-size="{size}" fill="{c["soft"]}">{escape(line)}</text>')
    return "\n".join(out + ["</svg>\n"])


def in_spanish(spec, words: dict):
    """The same diagram with its texts translated. A text without a translation is an error, not a surprise."""
    width, height, boxes, arrows = spec
    return (width, height, [(*b[:4], words[b[4]], words[b[5]], b[6]) for b in boxes],
            [(points, words[label], *rest) for points, label, *rest in arrows])


def main() -> None:
    name, dest = sys.argv[1], Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=True)
    for layout, spec in DIAGRAMS[name].items():
        versions = {"": spec}
        if name in SPANISH:
            versions["es-"] = in_spanish(spec, SPANISH[name])
        for language, version in versions.items():
            for theme, colours in THEMES.items():
                f = dest / f"flow-{layout}-{language}{theme}.svg"
                f.write_text(draw(*version, colours), encoding="utf-8")
                print(f"{f} ({f.stat().st_size / 1000:.1f} kB)")


if __name__ == "__main__":
    main()
