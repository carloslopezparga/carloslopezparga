"""Do the live sites work in Safari? On an iPhone (simulator) and on a Mac.

    python scripts/safari_live.py iphone
    python scripts/safari_live.py mac https://motionforge-gamma.vercel.app/workshop/coolevolve

`scripts/safari/test.py` looks after the pictures of the READMEs; this one opens the pages those READMEs link to. It
needs a Mac with Xcode: `.github/workflows/safari-live.yml` runs it on GitHub's. Each page is opened in the real Safari
and photographed a few times, and the photograph is read: it has to say what that page says. (A page of Safari's own,
"This Connection Is Not Private", is also something on the screen.) One that does not say it is opened again before it
counts. The machines of the workshop have to move too, in 3D or, without WebGL, in a recording: which of the two it was,
the photographs tell. And they have to stop when the system asks for less motion. The photographs are kept, so that a
person can look at them too.

Exit code: 0 everything as expected, 1 a page does not say what it should, or is still when it should move.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

from PIL import Image

spec = importlib.util.spec_from_file_location("safari_test", Path(__file__).parent / "safari/test.py")
safari = importlib.util.module_from_spec(spec)
spec.loader.exec_module(safari)

FORGE = "https://motionforge-gamma.vercel.app"
# What needs the live 3D says so in a browser without WebGL, such as the one of GitHub's Macs, and shows the recording:
# "This browser cannot show the 3D live". It is small print, and only its middle is always read without a mistake.
NO_3D = "cannot show the 3D"
# Each page and something it says where it opens, both on a phone and on a computer; or any of several things.
PAGES = {
    f"{FORGE}/workshop/coolevolve": "CoolEvolve",
    f"{FORGE}/workshop/job-hunt-copilot#4": "The ones that do not fit",     # the camera has to fly to that part
    f"{FORGE}/taller/quant-vol-stack#3": "Colas gordas",
    f"{FORGE}/workshop/motionforge": "The template this site is built with",
    f"{FORGE}/taller/oleacarb#2": "El calor",
    f"{FORGE}/workshop/prophero#3": "Launch readiness",
    f"{FORGE}/taller/quant-vol-stack#precio": "Distancia al precio a batir",
    f"{FORGE}/workshop/coolevolve#evoluciona": "Each dot is a program",
    f"{FORGE}/workshop/job-hunt-copilot#puntua": "Score a posting yourself",
    f"{FORGE}/workshop/quant-vol-stack#backtest": "Explore the backtest",
    f"{FORGE}/demo/job-hunt/report.html": "Job shortlist",
    f"{FORGE}/demo/quant/panel.html": "Simulador Polymarket",
    f"{FORGE}/workshop": "Open them up",
    f"{FORGE}/": "Ver los formatos",
    f"{FORGE}/galeria": "Galería de formatos",
    f"{FORGE}/en": "See the formats",
    f"{FORGE}/gallery": "Gallery of formats",
    f"{FORGE}/gallery/datos#timeline": ("Inside the timeline", NO_3D),
    f"{FORGE}/gallery/revelado#lo-tuyo": ("Make it yours", NO_3D),
    "https://oleacarb.vercel.app/": "Sigue una tonelada",
    "https://oleacarb.vercel.app/en": "Follow one tonne",
    "https://oleacarb.vercel.app/en#simulador": "When does the",
    "https://handover-demo.vercel.app/": "Embudo de viviendas",
}
TRIES = 3
# What Safari says when the page never came.
FAILED = ("This Connection Is Not Private", "Can't Open the Page", "Cannot open the page")
STAGE = (0.13, 0.46)                # where a machine is on the screen: under the clock, over the words
PAGE = (0.13, 0.86)


def is_machine(url: str) -> bool:
    path = url.split("#")[0].split("vercel.app")[-1].strip("/").split("/")
    part = url.partition("#")[2]        # a number is a piece of the machine; a word, something to try underneath
    return len(path) == 2 and path[0] in ("workshop", "taller") and (not part or part.isdigit())


def band(shot: Image.Image, part: tuple[float, float]) -> Image.Image:
    return shot.crop((0, round(shot.height * part[0]), shot.width, round(shot.height * part[1])))


def painted(shot: Image.Image) -> float:
    """Share of the screen that is not its most common colour: a blank page has none."""
    small = band(shot, PAGE).resize((200, 300)).quantize(32)
    return 1 - max(count for count, _ in small.getcolors()) / (200 * 300)


def plain(text: str) -> str:
    """Letters and figures only: how a line was broken, or an accent that was not read, does not matter."""
    return "".join(c for c in unicodedata.normalize("NFD", text).lower() if c.isalnum())


def reader() -> Path:
    tool = safari.OUT / "read"
    safari.sh("swiftc", "-O", str(Path(__file__).parent / "safari/read.swift"), "-o", str(tool))
    return tool


def certificate(url: str) -> str:
    """Who signed the site this Mac gets, and until when: for a page that Safari does not trust."""
    host = url.split("/")[2]
    try:
        chain = subprocess.run(["openssl", "s_client", "-connect", f"{host}:443", "-servername", host], input="",
                               capture_output=True, text=True, timeout=30).stdout
        return " ".join(subprocess.run(["openssl", "x509", "-noout", "-issuer", "-subject", "-dates"], input=chain,
                                       capture_output=True, text=True, timeout=30).stdout.split())
    except (OSError, subprocess.TimeoutExpired) as e:
        return f"no certificate: {e}"


def less_motion_on_mac(on: bool) -> None:
    """GitHub's Macs come with "reduce motion" on, and the pages obey it: it has to be off to see what moves."""
    for domain, key in (("com.apple.universalaccess", "reduceMotion"), ("com.apple.Accessibility", "ReduceMotionEnabled")):
        safari.sh("defaults", "write", domain, key, "-bool", "true" if on else "false")
    for app in ("cfprefsd", "Safari"):
        safari.sh("killall", app, check=False)
    time.sleep(5)


def main() -> int:
    where, pages = sys.argv[1], sys.argv[2:] or list(PAGES)
    safari.OUT.mkdir(exist_ok=True)
    read = reader()
    if where == "mac":
        less_motion_on_mac(False)
    browser = safari.IPhone() if where == "iphone" else safari.Mac()
    if where == "iphone":
        browser.look(dark=False)
        browser.open(pages[0])      # the first launch of Safari is slow and not worth measuring
        time.sleep(45)
    lines, code = [f"### {browser.name}", "", "| Page | On screen | Result |", "| --- | --- | --- |"], 0

    def visit(url: str, tag: str, note: str = "", should_move: bool = True) -> None:
        nonlocal code
        machine, words, before = is_machine(url), PAGES.get(url, ""), ""
        options = (words,) if isinstance(words, str) else words
        for attempt in range(TRIES):
            frames = safari.shots(browser, url, tag, 25 + 15 * attempt, 5 if machine else 2)
            says = safari.sh(str(read), str(safari.OUT / f"{tag}-{len(frames) - 1}.png"))
            found = [option for option in options if plain(option) in plain(says)]
            there = bool(found) and not any(plain(line) in plain(says) for line in FAILED)
            if there:
                words = found[0]
                break
            before = " ".join(says.split())[:600]
            print(f"{url} does not say «{' / '.join(options)}» but: {before}\n{certificate(url)}", flush=True)
        ink = painted(frames[-1])
        moved = safari.change([band(f, STAGE) for f in frames]) if machine else 0.0
        ok = there and ink > 0.02 and (not machine or (moved > safari.MOVES) == should_move)
        what = f"{ink:.0%} painted" + (f", {moved:.2%} changes" if machine else "")
        result = f"says «{words or ' '.join(says.split())[:60]}»" if there else f"does not say «{' / '.join(options)}»: {before}"
        if there and before:
            result += f", at try {attempt + 1}. Before: {before}"
        if machine:
            result += ", moves" if moved > safari.MOVES else ", still"
        lines.append(f"| {url.removeprefix('https://')}{note} | {what} | {result.replace('|', '/')}{'' if ok else ' ✗'} |")
        code = max(code, 0 if ok else 1)

    for n, url in enumerate(pages):
        visit(url, f"live-{n}")
    machines = [url for url in pages if is_machine(url)]
    if machines:
        if where == "iphone":
            browser.reduce_motion(True)
        else:
            less_motion_on_mac(True)
            browser = safari.Mac()
        visit(machines[0], "live-reduced", " (less motion)", should_move=False)
        if where == "iphone":
            browser.reduce_motion(False)
        else:
            less_motion_on_mac(False)

    report = "\n".join(lines) + "\n"
    print(report)
    (safari.OUT / "report.md").write_text(report, encoding="utf-8")
    return code


if __name__ == "__main__":
    sys.exit(main())
