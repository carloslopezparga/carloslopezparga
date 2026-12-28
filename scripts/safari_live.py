"""Do the live sites work in Safari? On an iPhone (simulator) and on a Mac.

    python scripts/safari_live.py iphone
    python scripts/safari_live.py mac https://motionforge-gamma.vercel.app/workshop/coolevolve

`scripts/safari/test.py` looks after the pictures of the READMEs; this one opens the pages those READMEs link to. It
needs a Mac with Xcode: `.github/workflows/safari-live.yml` runs it on GitHub's. Each page is opened in the real Safari
and photographed a few times. The machines of the workshop have to move, in 3D or, without WebGL, in a recording: which
of the two it was, the photographs tell. And they have to stop when the phone asks for less motion. The rest have to
draw something. The photographs are kept, so that a person can look at them too.

Exit code: 0 everything as expected, 1 something is blank, or still when it should move.
"""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

from PIL import Image

spec = importlib.util.spec_from_file_location("safari_test", Path(__file__).parent / "safari/test.py")
safari = importlib.util.module_from_spec(spec)
spec.loader.exec_module(safari)

FORGE = "https://motionforge-gamma.vercel.app"
PAGES = [
    f"{FORGE}/workshop/coolevolve",
    f"{FORGE}/workshop/job-hunt-copilot#4",         # with a part in the address: the camera has to fly to it
    f"{FORGE}/taller/quant-vol-stack#3",
    f"{FORGE}/workshop/motionforge",
    f"{FORGE}/taller/oleacarb#2",
    f"{FORGE}/taller/quant-vol-stack#precio",
    f"{FORGE}/demo/job-hunt/report.html",
    f"{FORGE}/workshop",
    f"{FORGE}/",
    f"{FORGE}/galeria",
    "https://oleacarb.vercel.app/",
    "https://handover-demo.vercel.app/",
]
STAGE = (0.13, 0.46)                # where a machine is on the screen: under the clock, over the words
PAGE = (0.13, 0.86)


def is_machine(url: str) -> bool:
    path = url.split("#")[0].split("vercel.app")[-1].strip("/").split("/")
    return len(path) == 2 and path[0] in ("workshop", "taller") and "#precio" not in url


def band(shot: Image.Image, part: tuple[float, float]) -> Image.Image:
    return shot.crop((0, round(shot.height * part[0]), shot.width, round(shot.height * part[1])))


def painted(shot: Image.Image) -> float:
    """Share of the screen that is not its most common colour: a blank page has none."""
    small = band(shot, PAGE).resize((200, 300)).quantize(32)
    return 1 - max(count for count, _ in small.getcolors()) / (200 * 300)


def main() -> int:
    where, pages = sys.argv[1], sys.argv[2:] or PAGES
    safari.OUT.mkdir(exist_ok=True)
    browser = safari.IPhone() if where == "iphone" else safari.Mac()
    if where == "iphone":
        browser.look(dark=False)
        browser.open(pages[0])      # the first launch of Safari is slow and not worth measuring
        time.sleep(45)
    lines, code = [f"### {browser.name}", "", "| Page | On screen | Result |", "| --- | --- | --- |"], 0

    def visit(url: str, tag: str, note: str = "", should_move: bool = True) -> None:
        nonlocal code
        machine = is_machine(url)
        frames = safari.shots(browser, url, tag, 25, 5 if machine else 2)
        ink = painted(frames[-1])
        moved = safari.change([band(f, STAGE) for f in frames]) if machine else 0.0
        ok = ink > 0.02 and (not machine or (moved > safari.MOVES) == should_move)
        what = f"{ink:.0%} painted" + (f", {moved:.2%} changes" if machine else "")
        result = ("moves" if moved > safari.MOVES else "still") if machine else ("drawn" if ink > 0.02 else "blank")
        lines.append(f"| {url.removeprefix('https://')}{note} | {what} | {result}{'' if ok else ' ✗'} |")
        code = max(code, 0 if ok else 1)

    for n, url in enumerate(pages):
        visit(url, f"live-{n}")
    machines = [url for url in pages if is_machine(url)]
    if where == "iphone" and machines:
        browser.reduce_motion(True)
        visit(machines[0], "live-reduced", " (less motion)", should_move=False)
        browser.reduce_motion(False)

    report = "\n".join(lines) + "\n"
    print(report)
    (safari.OUT / "report.md").write_text(report, encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
