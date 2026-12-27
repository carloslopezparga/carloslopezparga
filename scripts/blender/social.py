"""Social previews (1280 × 640): what a link to a repository shows on LinkedIn, X or WhatsApp.

    python scripts/blender/social.py --stills assets/taller --dest assets/social

GitHub only takes them by hand: Settings → General → Social preview → Edit.
"""
from __future__ import annotations

import argparse
import io
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

FONTS = Path(__file__).resolve().parent.parent / "fonts"
BG, INK, INK2, ORANGE = "#070B12", "#E8EEF4", "#A7B4C2", "#FF6A2B"
CARDS = {
    "carloslopezparga": ("line", "", ""),
    "coolevolve": ("racks", "CoolEvolve", "An agent that evolves control code you can read"),
    "job-hunt-copilot": ("sorter", "Job Hunt Copilot", "Finds, scores and drafts. You decide"),
    "quant-vol-stack": ("slices", "Quant Vol Stack", "HAR volatility and a Student-t, tested honestly"),
    "motionforge": ("forge", "MotionForge", "Animate a 3D scene once. Get the web and the video"),
    "oleacarb-project": ("kiln", "Oleacarb", "From olive pits to sodium-ion batteries"),
    "portfolio": ("network", "Carlos López Parga", "I turn manual operations into automated systems"),
    "handover-demo": ("record", "Handover demo", "No complete record, no signature"),
}


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    tt = TTFont(FONTS / name)
    tt.flavor = None
    buf = io.BytesIO()
    tt.save(buf)
    buf.seek(0)
    return ImageFont.truetype(buf, size)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", type=Path, required=True)
    ap.add_argument("--dest", type=Path, required=True)
    a = ap.parse_args()
    a.dest.mkdir(parents=True, exist_ok=True)
    big, small = font("chakra-petch-latin-700-normal.woff2", 58), font("ibm-plex-sans-latin-500-normal.woff2", 27)
    for repo, (scene, title, line) in CARDS.items():
        still = Image.open(a.stills / f"{scene}-dark.webp").convert("RGBA")
        card = Image.new("RGBA", (1280, 640), BG)
        room = 640 if not title else 500
        k = min(1240 / still.width, (room - 20) / still.height)
        still = still.resize((round(still.width * k), round(still.height * k)), Image.LANCZOS)
        card.alpha_composite(still, ((1280 - still.width) // 2, (room - still.height) // 2 + (0 if not title else 6)))
        if title:
            d = ImageDraw.Draw(card)
            d.text((56, 584), title, font=big, fill=INK, anchor="ls")
            end = 56 + d.textlength(title, font=big)
            d.rectangle([end + 8, 573, end + 19, 584], fill=ORANGE)
            d.text((1224, 583), line, font=small, fill=INK2, anchor="rs")
        card.convert("RGB").save(a.dest / f"{repo}.png")
        print(repo)


if __name__ == "__main__":
    main()
