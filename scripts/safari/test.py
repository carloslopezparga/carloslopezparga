"""Do the loops of the README move in Safari? On an iPhone (simulator) and on a Mac.

    python scripts/safari/test.py iphone
    python scripts/safari/test.py mac

Clones of other repositories in `other/` are tested too: every `other/<repo>/docs/*/*.avif`. It needs a Mac with Xcode;
`.github/workflows/safari.yml` runs it on GitHub's. It opens every loop in the real Safari, takes screenshots for as long
as the longest one lasts and compares them. Two controls say whether the test can be trusted:
a GIF that has to move and a photo that must not. If a control fails the result is "inconclusive", never "it works".

Exit code: 0 everything as expected, 1 a loop does not move (or moves when it should not), 2 inconclusive.
"""
from __future__ import annotations

import json
import subprocess
import sys
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from itertools import combinations
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out-safari"
PORT = 8123
OWNER = "https://github.com/carloslopezparga"
SCENES = sorted({p.name.rsplit("-", 1)[0] for p in (ROOT / "assets/taller").glob("*.avif")})
ROW, TOP = 64, 8                    # page.html
BATCH = 14                          # files that fit at once on the screen of a small iPhone, next to the controls
MOVES = 0.0008                      # share of the cell's pixels that differ between two screenshots
# Sections of the other READMEs, on github.com. For the still ones: the hues that prove that the picture is there,
# since a page that has not scrolled to it, or an SVG that Safari does not draw, would be just as still.
ORANGE, CYAN = (8, 28), (178, 200)
SECTIONS = [
    ("motionforge", "what-comes-out-of-it", True, ()),
    ("oleacarb-project", "qu%C3%A9-es", True, ()),
    ("motionforge", "how-it-works", False, (ORANGE, CYAN)),
    ("job-hunt-copilot", "architecture", False, (ORANGE, CYAN)),
    ("handover-demo", "the-problem-it-solves", False, (ORANGE,)),      # only its first box: it starts low on the screen
    ("quant-vol-stack", "out-of-sample-check-of-the-trading-rules", False, (CYAN,)),
    ("handover-demo", "docs/readme/flow-tall-{theme}.svg", False, (ORANGE, CYAN)),
    ("quant-vol-stack", "docs/assets/backtest-tall-{theme}.svg", False, (ORANGE, CYAN)),
    ("quant-vol-stack", "docs/assets/holdout-tall-{theme}.svg", False, (CYAN,)),
]


def sh(*cmd: str, check: bool = True, **kw) -> str:
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if check and r.returncode:
        raise RuntimeError(f"{' '.join(cmd)}\n{r.stdout}\n{r.stderr}")
    return r.stdout


def controls() -> list[str]:
    frames = []
    for k in range(10):
        im = Image.new("RGB", (320, 144), "white")
        ImageDraw.Draw(im).rectangle((k * 28, 40, k * 28 + 50, 100), fill="#d00")
        frames.append(im)
    frames[0].save(OUT / "moves.gif", save_all=True, append_images=frames[1:], duration=120, loop=0)
    frames[4].save(OUT / "still.png")
    return ["out-safari/moves.gif", "out-safari/still.png"]


class Quiet(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".avif": "image/avif", ".webp": "image/webp"}

    def log_message(self, *_):
        pass

    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except (BrokenPipeError, ConnectionResetError):     # Safari changed its mind and left
            pass


class IPhone:
    def __init__(self):
        found = json.loads(sh("xcrun", "simctl", "list", "devices", "available", "-j"))["devices"]
        phones = [(rt, d) for rt, ds in found.items() if "iOS" in rt for d in ds if d["name"].startswith("iPhone")]
        # the newest system, and a tall screen: on an iPhone SE some diagrams start below what a screenshot sees
        runtime, phone = max(phones, key=lambda p: ([int(n) for n in p[0].split("iOS-")[1].split("-")],
                                                    p[1]["name"].endswith("Pro Max"), p[1]["name"]))
        self.id = phone["udid"]
        self.name = f"{phone['name']}, iOS {runtime.split('iOS-')[1].replace('-', '.')}"
        if phone["state"] != "Booted":
            sh("xcrun", "simctl", "boot", self.id)
        print("Booting", self.name, flush=True)
        sh("xcrun", "simctl", "bootstatus", self.id, "-b", timeout=900)
        time.sleep(30)

    def look(self, dark: bool):
        sh("xcrun", "simctl", "ui", self.id, "appearance", "dark" if dark else "light")

    def reduce_motion(self, on: bool):
        for key in ("ReduceMotionEnabled", "ReduceMotionReduceSlideTransitionsPreference"):
            sh("xcrun", "simctl", "spawn", self.id, "defaults", "write", "com.apple.Accessibility", key,
               "-bool", "true" if on else "false", check=False)
        sh("xcrun", "simctl", "spawn", self.id, "notifyutil", "-p", "com.apple.accessibility.reduce.motion.status",
           check=False)
        self.close()

    def open(self, url: str):
        error = ""
        for _ in range(12):         # a simulator that has just started refuses for a while
            try:
                r = subprocess.run(["xcrun", "simctl", "openurl", self.id, url], capture_output=True, text=True,
                                   timeout=90)
                if not r.returncode:
                    return
                error = r.stderr.strip()
            except subprocess.TimeoutExpired:
                error = "openurl took more than 90 s"
            print("Safari is not ready:", error[:300], flush=True)
            time.sleep(20)
        raise RuntimeError(f"Safari did not open: {error}")

    def close(self):
        sh("xcrun", "simctl", "terminate", self.id, "com.apple.mobilesafari", check=False)
        time.sleep(3)

    def shot(self, to: Path):
        sh("xcrun", "simctl", "io", self.id, "screenshot", str(to))

    def film(self, to: Path, seconds: float):
        p = subprocess.Popen(["xcrun", "simctl", "io", self.id, "recordVideo", "--codec=h264", "--force", str(to)],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(seconds)
        p.send_signal(2)
        p.wait(timeout=60)


class Mac:
    def __init__(self):
        self.d, version = None, sh("defaults", "read", "/Applications/Safari.app/Contents/Info", "CFBundleShortVersionString")
        self.name = f"Safari {version.strip()}, macOS {sh('sw_vers', '-productVersion').strip()}"
        sh("open", "-a", "Safari")          # the first launch can take longer than the driver is willing to wait
        time.sleep(45)
        from selenium import webdriver
        from selenium.common.exceptions import WebDriverException
        for _ in range(2):
            try:
                self.d = webdriver.Safari()
                self.d.set_window_rect(0, 0, 500, 900)
                return
            except WebDriverException as e:
                print("No session with Safari:", str(e)[:200], flush=True)
                time.sleep(20)
        print("Going on without the driver: opening the pages as a person would", flush=True)

    def open(self, url: str):
        if self.d:
            self.d.get(url)
        else:
            sh("open", "-a", "Safari", url)

    def close(self):                # there is one window: every page takes the place of the last one
        pass

    def shot(self, to: Path):
        sh("screencapture", "-x", str(to))


def cells(shot: Image.Image, n: int) -> list[tuple[int, int, int, int]]:
    """Where each cell of page.html is, from the magenta line on top of the page."""
    im = shot.convert("RGB")
    w, h = im.size
    row = lambda y: [im.getpixel((x, y)) for x in range(0, w, 4)]                               # noqa: E731
    pink = lambda p: p[0] > 200 and p[1] < 90 and p[2] > 200                                    # noqa: E731
    ys = [y for y in range(0, h) if sum(map(pink, row(y))) > w / 4 * 0.2]
    if not ys:
        raise LookupError("the test page is not on the screen")
    y0 = ys[0]
    scale = max(1, round(sum(1 for y in ys if y < y0 + 60) / TOP))
    xs = [x for x in range(w) if pink(im.getpixel((x, y0 + 2 * scale)))]
    left, half = xs[0], (xs[-1] - xs[0] + 1) // 2
    if y0 + (TOP + (n + 1) // 2 * ROW) * scale > h:
        raise ValueError(f"{n} loops do not fit on the screen: the last ones would seem still")
    return [(left + (i % 2) * half, y0 + (TOP + (i // 2) * ROW) * scale,
             left + (i % 2 + 1) * half, y0 + (TOP + (i // 2 + 1) * ROW) * scale) for i in range(n)]


def change(frames: list[Image.Image]) -> float:
    """The largest share of the pixels that differs between two of the screenshots."""
    found = [0.0]
    for a, b in combinations(frames, 2):
        diff = ImageChops.difference(a, b).convert("L").point(lambda v: 255 if v > 24 else 0)
        found.append(diff.histogram()[255] / (diff.width * diff.height))
    return max(found)


def lasts(file: Path) -> float:
    """Seconds. The film of a page rests now and then so that it can be read: only the whole of it says if it moves."""
    if file.suffix != ".avif" or not file.exists():
        return 0
    with Image.open(file) as im:
        im.load()
        return getattr(im, "n_frames", 1) * im.info.get("duration", 0) / 1000


def shots(browser, url: str, tag: str, wait: float, n: int = 8, seconds: float = 0) -> list[Image.Image]:
    """`n` photographs at least, and as many more as it takes to cover those seconds."""
    print("Looking at", tag, flush=True)
    browser.open(url)
    time.sleep(wait)
    files, start = [], time.monotonic()
    while len(files) < n or time.monotonic() - start < seconds:
        files.append(OUT / f"{tag}-{len(files)}.png")
        browser.shot(files[-1])
        time.sleep(0.55)            # eight of them cover a loop of 4 s: the slow ones have time to move
        if len(files) > 3 and time.monotonic() - start > max(20, seconds):  # a page full of loops: a minute each
            break
    return [Image.open(f).convert("RGB") for f in files]


def motion(browser, names: list[str], url: str, tag: str, wait: float = 9, should_move: bool = True) -> dict[str, float]:
    """How much each cell of the page changes; the first two are the controls. Whatever is not as it should be gets
    another look: a slow phone is late with a picture, or stops for a while. Safari is closed first, since on the phone
    every page opens a tab, and with a few of them full of loops the next one can stay blank."""
    longest = max(lasts(ROOT / name) for name in names)
    got = dict.fromkeys(names, 0.0)     # if the page never appears not even the control moves: inconclusive
    for attempt in range(5):        # Safari takes its time after being closed: look again until the page is there
        frames = shots(browser, url, tag, wait + 15 * attempt, seconds=longest)
        try:
            boxes = cells(frames[0], len(names))
            cells(frames[-1], len(names))
        except LookupError as e:
            print(e, flush=True)
            browser.close()
            continue
        got = {name: change([f.crop(box) for f in frames]) for name, box in zip(names, boxes)}
        if [share > MOVES for share in got.values()] == [True, False] + [should_move] * (len(names) - 2) or attempt > 1:
            break
        print("Not as it should be: looking again", flush=True)
        browser.close()
    return got


def github(browser, url: str, tag: str, should_move: bool) -> float:
    """A README as GitHub serves it: the only thing that can move in that page is a loop."""
    share = 0.0
    for attempt in range(3):
        frames = shots(browser, url, tag, 25 + 20 * attempt)
        w, h = frames[0].size
        share = change([f.crop((0, round(h * 0.06), w, round(h * 0.86))) for f in frames])     # without clock or toolbar
        if (share > MOVES) == should_move:
            break
        print("Not as it should be: looking again", flush=True)
        browser.close()
    return share


def shows(shot: Image.Image, hue: tuple[int, int]) -> float:
    """Share of the screen, without clock or toolbar, painted in a strong colour of that range of hues (degrees)."""
    w, h = shot.size
    hsv = shot.crop((0, round(h * 0.12), w, round(h * 0.86))).convert("HSV")
    a, b = (round(v / 360 * 255) for v in hue)
    H, S, V = (band.point(rule) for band, rule in zip(hsv.split(), (
        lambda v: 255 * (a <= v <= b), lambda v: 255 * (v > 130), lambda v: 255 * (v > 110))))
    both = ImageChops.multiply(ImageChops.multiply(H, S), V)
    return both.histogram()[255] / (both.width * both.height)


def section(browser, repo: str, part: str, should_move: bool, hues, tag: str) -> tuple[bool, str]:
    """One section of a README on github.com, or one drawing of its clone, whole and as wide as the screen. The page of
    GitHub is opened twice: the first time it is still loading when it should jump to the section, and it stays at the top."""
    if part.endswith(".svg"):
        back = "#0d1117" if "dark" in part else "#fff"
        (OUT / f"{tag}.html").write_text(
            f'<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><body style="margin:90px 16px;'
            f'background:{back}"><img src="/other/{repo}/{part}" style="width:100%" alt="">', encoding="utf-8")
        url = f"http://localhost:{PORT}/out-safari/{tag}.html"
    else:
        url = f"{OWNER}/{repo}/blob/main/README.md#{part}"
        browser.open(url)
        time.sleep(14)
    frames = shots(browser, url, tag, 14, 8 if should_move else 4)
    share = change([f.crop((0, round(f.height * 0.12), f.width, round(f.height * 0.86))) for f in frames])
    if should_move:
        return share > MOVES, f"{share:.2%} | {'moves' if share > MOVES else 'still'}"
    if share > MOVES:           # the cover, at the top of the page, has the same colours but it moves
        return False, f"{share:.2%} | moves: this is not the section"
    seen = [shows(frames[-1], hue) for hue in hues]
    ok = min(seen) > 0.0001
    return ok, f"{', '.join(f'{v:.2%}' for v in seen)} in its colours | {'on the screen' if ok else 'not on the screen'}"


def by_screens(names: list[str]) -> list[list[str]]:
    return [names[i:i + BATCH] for i in range(0, len(names), BATCH)]


def main() -> int:
    where = sys.argv[1]
    OUT.mkdir(exist_ok=True)
    ctl = controls()
    threading.Thread(target=ThreadingHTTPServer(("127.0.0.1", PORT), partial(Quiet, directory=str(ROOT))).serve_forever,
                     daemon=True).start()
    page = f"http://localhost:{PORT}/scripts/safari/page.html"
    loops = [f"assets/taller/{s}-{t}.avif" for s in SCENES for t in ("dark", "light")]
    browser = IPhone() if where == "iphone" else Mac()
    lines, code = [f"### {browser.name}", "", "| File | Changes on screen | Result |", "| --- | --- | --- |"], 0

    def judge(got: dict[str, float], should_move) -> None:
        nonlocal code
        trusted = got[ctl[0]] > MOVES >= got[ctl[1]]
        for name, share in got.items():
            moves, want = share > MOVES, name == ctl[0] or (name != ctl[1] and should_move)
            ok = moves == want
            lines.append(f"| {name} | {share:.2%} | {'moves' if moves else 'still'}{'' if ok else ' ✗'} |")
            if not ok and trusted:
                code = max(code, 1)
        if not trusted:
            lines.append("| **Controls failed: inconclusive** | | |")
            code = 2

    if where == "iphone":
        browser.look(dark=False)
        browser.open(page)          # the first launch of Safari is slow and not worth measuring
        time.sleep(40)
    others = [str(f.relative_to(ROOT)) for f in sorted(ROOT.glob("other/*/docs/*/*.avif"))]
    batches = by_screens(loops) + by_screens(others)
    for k, batch in enumerate(batches):
        names = ctl + batch
        got = motion(browser, names, f"{page}?files={','.join(names)}", f"loops-{k}")
        for n, name in enumerate(batch):
            if got[name] > MOVES or got[ctl[0]] <= MOVES:
                continue
            # Fourteen at once are a lot for a Mac without a graphics card, and in a README there is only one or two.
            alone = ctl + [name]
            got[name] = motion(browser, alone, f"{page}?files={','.join(alone)}", f"alone-{k}-{n}")[name]
            print(f"{name} was still with the others. Alone, {got[name]:.2%} changes", flush=True)
        judge(got, True)

    if where == "iphone" and others:
        for theme in ("dark", "light"):
            browser.look(theme == "dark")
            for n, (repo, part, should_move, hues) in enumerate(SECTIONS):
                part = part.format(theme=theme)
                ok, what = section(browser, repo, part, should_move, hues, f"github-{n}-{repo}-{theme}")
                lines.append(f"| **{repo}, {part} ({theme})** | {what}{'' if ok else ' ✗'} |")
                code = max(code, 0 if ok else 1)

    if where == "iphone":
        for tag, dark, reduced in (("theme-dark", True, False), ("theme-light", False, False),
                                   ("reduced-dark", True, True), ("reduced-light", False, True)):
            browser.look(dark)
            if reduced and tag == "reduced-dark":
                browser.reduce_motion(True)
            lines.append(f"| **The README's `<picture>`: {tag}** | | |")
            for n, scenes in enumerate(by_screens([f"assets/taller/{s}" for s in SCENES])):
                query = f"{page}?files={','.join(ctl)}&picture={','.join(scenes)}"
                judge(motion(browser, ctl + [f"{s} ({tag})" for s in scenes], query, f"{tag}-{n}", 14 if reduced else 9,
                             not reduced), not reduced)
            if len(sys.argv) > 2:
                share = github(browser, sys.argv[2], f"github-{tag}", not reduced)
                ok = (share > MOVES) != reduced
                lines.append(f"| **The page on github.com ({tag})** | {share:.2%} | "
                             f"{'moves' if share > MOVES else 'still'}{'' if ok else ' ✗'} |")
                code = max(code, 0 if ok else 1)
                if not reduced:
                    browser.film(OUT / f"github-{tag}.mp4", 10)
        browser.reduce_motion(False)

    report = "\n".join(lines) + "\n"
    print(report)
    (OUT / "report.md").write_text(report, encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
