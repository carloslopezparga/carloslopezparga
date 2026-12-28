"""Checks a repository's READMEs: files, links, weight and basic accessibility. Standard library only.

    python scripts/check_readme.py .                # this repository
    python scripts/check_readme.py ../coolevolve
    python scripts/check_readme.py . --offline      # skip the links to other sites
    python scripts/check_readme.py . --own https://site.example=http://localhost:3000

`--own` looks for the pages of the project's own website in a copy that is running here: a change can add a page
and link it from the README at the same time.

It fails if:
- a local file or anchor does not exist, or a link is broken;
- a picture has no useful alternative text, or weighs too much, alone or with the rest of the page;
- a loop has no still version for `prefers-reduced-motion`, does not move, or is transparent (Safari paints it black);
- a heading skips a level, or a table has a column without a name;
- something does not fit on a phone: a table, or a line of code (there, whoever uses the keyboard cannot scroll it).

`python -m unittest discover -s tests` checks that it really notices each of them.
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from two_languages import differences

ONE_FILE, ONE_VISIT = 700_000, 3_000_000        # bytes: heaviest image, and all the images of one theme
PHONE = 294                                     # px: what a README gets on a small phone, of 360
CODE_LINE = 32                                  # characters: a block of code has 16 px of air on each side
BLOCKS_BOTS = {"www.linkedin.com", "linkedin.com"}  # they answer 999 to anything that is not a browser


def anchors(text: str) -> set[str]:
    """The ids GitHub gives to the headings of a Markdown file."""
    found, seen = set(), {}
    for title in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", re.sub(r"```.*?```", "", text, flags=re.S), flags=re.M):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
        title = re.sub(r"<[^>]+>|&\w+;", "", title)
        slug = re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        found.add(f"{slug}-{n}" if n else slug)
    return found | set(re.findall(r'(?:id|name)="([^"]+)"', text))


def own_page(url: str, own: tuple[str, str] | None) -> str:
    """The address to ask for: the running copy if the link goes to the project's own website."""
    if own and (url == own[0] or url.startswith((own[0] + "/", own[0] + "#", own[0] + "?"))):
        return own[1] + url[len(own[0]):]
    return url


def alive(url: str) -> str | None:
    host = urllib.parse.urlsplit(url).netloc
    if host in BLOCKS_BOTS:
        return None
    error = ""
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (readme check)"})
            with urllib.request.urlopen(req, timeout=30):
                return None
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):        # alive, but it does not like scripts
                return None
            error = str(e.code)
        except Exception as e:  # noqa: BLE001
            error = type(e).__name__
    return error


def loop_problem(avif: Path) -> str | None:
    """An animated AVIF, read just enough to know that it moves and that it is opaque."""
    data = avif.read_bytes()
    table = data.find(b"stsz")                  # one entry per frame: version, size, count
    frames = int.from_bytes(data[table + 12:table + 16], "big") if table > 0 else 1
    if frames < 2:
        return "does not move: it has one frame"
    if b"auxiliary:alpha" in data:
        return "is transparent: Safari shows a black box"
    return None


def cell_width(cell: str) -> float:
    """The narrowest a cell can get on GitHub, in px: its longest piece without a place to break the line."""
    cell = re.sub(r"\]\([^)]*\)|\[|\*", "", re.sub(r"<br\s*/?>", " ", cell).replace("\\|", "|").replace("&nbsp;", "_"))
    pieces = [0.0]
    for code, words in re.findall(r"(`[^`]*`)|([^`]+)", cell):
        words = re.sub(r"<[^>]+>", "", words)
        for piece in re.findall(r"[^\s-]+-?|-", code.strip("`") or words):
            pieces.append(len(piece) * 8.2 + 11 if code else len(piece) * 8.4)
    return max(pieces) + 27


def layout(text: str) -> list[str]:
    """What the page would look like: headings, tables and code."""
    problems, level, code, table = [], 6, "", []      # the first heading can be of any level
    for line in text.split("\n") + [""]:
        if line.lstrip().startswith("```"):
            code = "" if code else (line.strip("` ") or "text")
            continue
        if code:
            if code != "mermaid" and len(line) > CODE_LINE:
                problems.append(f"line of code of {len(line)} characters, a phone shows {CODE_LINE}: {line}")
            continue
        if m := re.match(r"(#{1,6}) ", line):
            if len(m[1]) > level + 1:
                problems.append(f"heading that skips a level: {line}")
            level = len(m[1])
        if line.startswith("|"):
            table.append([c.strip() for c in re.split(r"(?<!\\)\|", line.strip()[1:-1])])
        elif table:
            name = " | ".join(table[0])[:60]
            if "" in table[0]:
                problems.append(f"table with a column without a name: {name}")
            width = sum(max(map(cell_width, column)) for column in zip(*(table[:1] + table[2:])))
            if width > PHONE:
                problems.append(f"table too wide for a phone (about {width:.0f} px, there are {PHONE}): {name}")
            table = []
    return problems


def check(readme: Path, root: Path, offline: bool, own: tuple[str, str] | None = None) -> list[str]:
    text = readme.read_text(encoding="utf-8")
    code_free = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.S))
    problems = layout(text)

    # pictures
    for tag in re.findall(r"<img\b[^>]*>", code_free):
        alt = re.search(r'alt="([^"]*)"', tag)
        src = re.search(r'src="([^"]*)"', tag)
        if not alt or len(alt.group(1)) < 12:
            problems.append(f"image without a useful alt: {src.group(1) if src else tag}")
    problems += [f"image without a useful alt: {src}" for alt, src in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)", code_free)
                 if len(alt) < 3]
    for pic in re.findall(r"<picture>.*?</picture>", code_free, flags=re.S):
        if ".avif" in pic and "prefers-reduced-motion" not in pic:
            problems.append(f"animated picture without a still version: {pic[:90]}…")

    # weight: what one visitor downloads, per theme
    visit = {"dark": 0, "light": 0}
    for pic in re.findall(r"<picture>.*?</picture>|<img\b[^>]*>", code_free, flags=re.S):
        files = [f for f in re.findall(r'(?:srcset|src)="([^"]+)"', pic) if not f.startswith("http")]
        for f in files:
            size = (root / f).stat().st_size if (root / f).exists() else 0
            if size > ONE_FILE:
                problems.append(f"{f} weighs {size / 1e6:.1f} MB")
            if size and f.endswith(".avif") and (why := loop_problem(root / f)):
                problems.append(f"{f} {why}")
        for theme, other in (("dark", "light"), ("light", "dark")):
            mine = [f for f in files if f"-{other}." not in f]
            moving = [f for f in mine if f.endswith(".avif")] or mine
            if moving and (root / moving[0]).exists():
                visit[theme] += (root / moving[0]).stat().st_size
    for theme, size in visit.items():
        if size > ONE_VISIT:
            problems.append(f"the {theme} theme downloads {size / 1e6:.1f} MB of images")

    # links
    links = set(re.findall(r"\]\(([^)\s]+)\)", code_free)) | set(re.findall(r'(?:href|src|srcset)="([^"]+)"', code_free))
    links |= set(re.findall(r"<(https?://[^>\s]+)>", code_free))
    web = []
    for link in sorted(links):
        if link.startswith("http://localhost"):
            continue
        # the page of one of its own workflows does not exist until the workflow is in the main branch: its file does
        flow = re.fullmatch(r"https://github\.com/[^/]+/([^/]+)/actions/workflows/([\w.-]+\.ya?ml)", link)
        if flow and flow[1] == root.name:
            if not (root / ".github" / "workflows" / flow[2]).exists():
                problems.append(f"missing workflow: {link}")
        elif link.startswith(("http://", "https://")):
            web.append(link)
        elif not link.startswith("mailto:"):
            path, _, anchor = link.partition("#")
            target = (readme.parent / urllib.parse.unquote(path)).resolve() if path else readme
            if not target.exists():
                problems.append(f"missing file: {link}")
            elif anchor and target.suffix == ".md" and urllib.parse.unquote(anchor) not in anchors(
                    target.read_text(encoding="utf-8")):
                problems.append(f"missing section: {link}")
    if not offline:
        with ThreadPoolExecutor(8) as pool:
            asked = [own_page(u, own) for u in web]
            problems += [f"broken link ({e}): {u}" for u, e in zip(web, pool.map(alive, asked)) if e]
    print(f"{readme.relative_to(root.parent)}: {len(links)} links, "
          f"{visit['dark'] / 1e6:.2f} MB dark, {visit['light'] / 1e6:.2f} MB light, {len(problems)} problems")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", type=Path, nargs="?", default=Path("."))
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--own", metavar="SITE=COPY", help="website of the project, and where a copy of it is running")
    ap.add_argument("--mirror", action="store_true", help="README.md and README.es.md have to say the same")
    a = ap.parse_args()
    root = a.repo.resolve()
    own = tuple(part.rstrip("/") for part in a.own.split("=", 1)) if a.own else None
    problems = [p for f in sorted(root.glob("README*.md")) for p in check(f, root, a.offline, own)]
    if a.mirror:
        problems += differences(*((root / f).read_text(encoding="utf-8") for f in ("README.md", "README.es.md")))
    for p in problems:
        print("  ✗", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
