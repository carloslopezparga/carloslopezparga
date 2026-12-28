"""Pack rendered frames into what a README shows.

    python scripts/blender/pack.py line

For each theme it writes `<scene>-<theme>.avif` (the loop) and
`<scene>-<theme>.webp` (one frame: for `prefers-reduced-motion`, and for the few
browsers without AVIF).

Why AVIF: it stores what moves, like a video. The same loop as an animated WebP
weighs eight to ten times more. It is made with SVT-AV1: at the size the loops
are shown, nobody can tell them from the ones of the encoder inside Pillow, and
they weigh a third less.

Why the loop is not transparent: Safari and every browser on an iPhone play an
animated AVIF but ignore its alpha channel, and would show a black box. So each
theme's loop is laid over the colour of GitHub's page in that theme. The still
frame is transparent.
"""
from __future__ import annotations

import argparse
import ast
import os
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
# github.com is #0D1117 and #FFFFFF; the dark one goes in one step off so that it comes out right after encoding
HEROES = {"line", "forward", "campus"}      # they fill the page; the rest are shown at 440 px, half of 880
PAGE = {"dark": (13, 16, 23), "light": (255, 255, 255)}
CRF = 42                                    # lower is heavier. From here down, nobody can tell it from the frames
BT709 = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "iec61966-2-1", "-color_range", "pc"]


def constants(scene: str) -> dict:
    """The scene's constants, read without importing it (that would need Blender)."""
    found = {}
    for node in ast.parse((HERE / "scenes" / f"{scene}.py").read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            try:
                found[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:
                pass
    return found


def load(files: list[Path], width: int | None) -> np.ndarray:
    frames = []
    for f in files:
        im = Image.open(f).convert("RGBA")
        if width and width != im.width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        frames.append(np.asarray(im))
    return np.stack(frames)


def rows(frames: np.ndarray, pad: int = 10) -> tuple[int, int]:
    """First and last row with something in them (a shadow fainter than 4 % does not count)."""
    used = np.flatnonzero((frames[..., 3].max(axis=0) > 10).any(axis=1))
    return max(0, used[0] - pad), min(frames.shape[1], used[-1] + pad)


def steady(frames: np.ndarray, limit: int = 6) -> np.ndarray:
    """What does not move, does not change: pixels close to the loop's median take its value. The ones that are
    neither still nor moving, as in the shadow of something that comes and goes, stay in between: no step shows."""
    med = np.median(frames[::2], axis=0).astype(np.uint8).astype(np.float32)
    out = np.empty_like(frames)
    for i, a in enumerate(frames):
        moved = ((np.abs(a - med).max(axis=-1) - limit / 2) / limit).clip(0, 1)
        near = moved.copy()                       # …unless something is moving right next to them
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                np.maximum(near, np.roll(moved, (dy, dx), (0, 1)), out=near)
        out[i] = np.rint(med + (a - med) * near[..., None]).astype(np.uint8)
    return out


def feather(frames: np.ndarray, share: float = 0.03, shadow: float = 0.14) -> np.ndarray:
    """Let the shadow die before the border of the picture: no box around the set. Where there is nothing but
    shadow it has a long way to do it; the solid parts keep whole, and their own fade stops short of them."""
    h, w = frames.shape[1:3]
    solid = frames[..., 3].max(axis=0) > 150
    ys, xs = np.flatnonzero(solid.any(axis=1)), np.flatnonzero(solid.any(axis=0))
    room = [ys[0], h - 1 - ys[-1], xs[0], w - 1 - xs[-1]]

    def ramp(n, first, last):
        d = np.minimum(np.arange(n) / first, np.arange(n)[::-1] / last).clip(0, 1)
        return d * d * (3 - 2 * d)

    def mask(sides):
        top, bottom, left, right = (max(1, side) for side in sides)
        return np.minimum.outer(ramp(h, top, bottom), ramp(w, left, right)).astype(np.float32)

    near = mask([min(round(w * share), r - 2) for r in room])
    far = mask([round(w * shadow)] * 4)
    out = frames.copy()
    for frame in out:                                           # one by one: all together they do not fit in memory
        alpha = frame[..., 3].astype(np.float32)
        body = ((alpha - 130) / 90).clip(0, 1)                  # 0 is shadow, 1 is a thing
        # the faintest tail of the shadow goes to nothing smoothly, so its limit never shows
        frame[..., 3] = np.rint((alpha * (far + (near - far) * body) - 5).clip(0) * (255 / 250)).astype(np.uint8)
        frame[frame[..., 3] == 0] = 0
    return out


def over(frames: np.ndarray, page: tuple[int, int, int]) -> np.ndarray:
    """Lay the frames over a page of that colour."""
    out = np.empty((*frames.shape[:3], 3), np.uint8)
    for i, f in enumerate(frames):
        a = f[..., 3:].astype(np.float32) / 255
        out[i] = np.rint(f[..., :3] * a + np.array(page, np.float32) * (1 - a))
    return out


def planes(frame: np.ndarray) -> bytes:
    """RGB as the encoder wants it: light, and colour at half the size. Rounded once, so that the white of the page
    is still white: ffmpeg's own conversion leaves it two steps greener, and the picture gets a border."""
    r, g, b = np.moveaxis(frame.astype(np.float32), -1, 0)
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    parts = [y]
    for c in ((b - y) / 1.8556, (r - y) / 1.5748):
        parts.append((c[0::2, 0::2] + c[1::2, 0::2] + c[0::2, 1::2] + c[1::2, 1::2]) / 4 + 128)
    return b"".join(np.rint(p).clip(0, 255).astype(np.uint8).tobytes() for p in parts)


def ffmpeg() -> str:
    """The one that `pip install imageio-ffmpeg` brings, or else the one of the computer."""
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return "ffmpeg"


def save_loop(frames: np.ndarray, path: Path, fps: float, crf: int = CRF) -> None:
    """An animated AVIF that plays forever. Width and height have to be even."""
    h, w = frames.shape[1:3]
    subprocess.run([ffmpeg(), "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", *BT709, "-s", f"{w}x{h}",
                    "-r", str(fps), "-i", "-", *BT709, "-c:v", "libsvtav1", "-preset", "2", "-crf", str(crf),
                    "-g", "600", "-svtav1-params", "tune=0", str(path)],
                   input=b"".join(planes(f) for f in frames), check=True, env={**os.environ, "SVT_LOG": "1"})     # 1: only errors


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--frames", type=Path, default=ROOT / "out")
    ap.add_argument("--dest", type=Path, default=ROOT / "assets" / "taller")
    ap.add_argument("--width", type=int, help="reduce to this width (default: the WIDTH of the scene, or 880, and 1600 for the heroes)")
    ap.add_argument("--crf", type=int, default=CRF, help=f"quality, {CRF} by default: lower is better, and heavier")
    ap.add_argument("--fps", type=float)
    ap.add_argument("--name", help="name of the files, if not the scene's")
    a = ap.parse_args()
    const = constants(a.scene)
    a.width = a.width or const.get("WIDTH") or (1600 if a.scene in HEROES else 880)

    fps, still, name = a.fps or const.get("FPS", 18), const.get("STILL", 0.25), a.name or a.scene
    a.dest.mkdir(parents=True, exist_ok=True)
    sets = {}
    for theme in ("dark", "light"):
        files = sorted((a.frames / f"{a.scene}-{theme}").glob("*.png"))
        if not files:
            continue
        if len(files) != const["FRAMES"]:
            raise SystemExit(f"{a.scene}-{theme}: {len(files)} frames, expected {const['FRAMES']}")
        sets[theme] = load(files, a.width)
    limits = [rows(f) for f in sets.values()]
    y0, y1 = min(l[0] for l in limits), max(l[1] for l in limits)   # both themes, same shape
    y1 -= (y1 - y0) % 2
    for theme, frames in sets.items():
        frames = feather(steady(frames[:, y0:y1]))
        loop = a.dest / f"{name}-{theme}.avif"
        save_loop(over(frames, PAGE[theme]), loop, fps, a.crf)
        Image.fromarray(frames[round(still * len(frames)) % len(frames)]).save(a.dest / f"{name}-{theme}.webp", quality=88, method=6)
        print(f"{loop.name}: {len(frames)} frames, {frames.shape[2]}×{frames.shape[1]}, {loop.stat().st_size / 1e3:.0f} kB")


if __name__ == "__main__":
    main()
