"""Pack rendered frames into what the README shows.

    python scripts/blender/pack.py line --frames out --dest assets/taller

For each theme it writes `<scene>-<theme>.webp` (the loop) and
`<scene>-<theme>-still.webp` (one frame, for `prefers-reduced-motion`), both
with a transparent background: the shadow falls on whatever page is behind.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent


def crop_box(files: list[Path], pad: int = 6) -> tuple[int, int, int, int]:
    """What is actually drawn across the whole loop (shadows fainter than 2 % do not count)."""
    box = None
    for f in files:
        b = Image.open(f).getchannel("A").point(lambda a: 255 if a > 5 else 0).getbbox()
        if b:
            box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    w, h = Image.open(files[0]).size
    return 0, max(0, box[1] - pad), w, min(h, box[3] + pad)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--frames", type=Path, required=True)
    ap.add_argument("--dest", type=Path, required=True)
    ap.add_argument("--width", type=int)
    ap.add_argument("--quality", type=int, default=78)
    ap.add_argument("--fps", type=float)
    a = ap.parse_args()

    import ast  # read the constants without importing the scene, which would need Blender
    tree = ast.parse((HERE / "scenes" / f"{a.scene}.py").read_text(encoding="utf-8"))
    const = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            try:
                const[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    fps = a.fps or const.get("FPS", 18)
    still = const.get("STILL", 0.25)
    a.dest.mkdir(parents=True, exist_ok=True)
    folders = [(t, sorted((a.frames / f"{a.scene}-{t}").glob("*.png"))) for t in ("dark", "light")]
    folders = [(t, f) for t, f in folders if f]
    boxes = [crop_box(f) for _, f in folders]
    box = (0, min(b[1] for b in boxes), boxes[0][2], max(b[3] for b in boxes))  # both themes, same shape
    for theme, files in folders:
        if len(files) != const["FRAMES"]:
            raise SystemExit(f"{a.scene}-{theme}: {len(files)} frames, expected {const['FRAMES']}")
        frames = []
        for f in files:
            im = Image.open(f).convert("RGBA").crop(box)
            if a.width and a.width != im.width:
                im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
            # fully transparent pixels carry no colour, so they cost nothing
            clear = Image.new("RGBA", im.size, (0, 0, 0, 0))
            mask = im.getchannel("A").point(lambda v: 255 if v > 3 else 0)
            clear.paste(im, (0, 0), mask)
            frames.append(clear)
        loop = a.dest / f"{a.scene}-{theme}.webp"
        frames[0].save(loop, save_all=True, append_images=frames[1:], duration=round(1000 / fps), loop=0,
                       quality=a.quality, alpha_quality=80, method=6, minimize_size=True)
        frames[round(still * len(frames)) % len(frames)].save(a.dest / f"{a.scene}-{theme}-still.webp", quality=86, method=6)
        print(f"{loop.name}: {len(frames)} frames, {frames[0].width}×{frames[0].height}, "
              f"{loop.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
