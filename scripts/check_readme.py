"""Checks a repository's READMEs: files, links, weight and basic accessibility. Standard library only.

    python scripts/check_readme.py .                # this repository
    python scripts/check_readme.py ../coolevolve
    python scripts/check_readme.py . --offline      # skip the links to other sites

It fails if a local file or anchor does not exist, a link is broken, a picture has no useful alternative
text, an animated picture has no still version for `prefers-reduced-motion`, or the images one visitor
downloads weigh too much.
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

ONE_FILE, ONE_VISIT = 1_000_000, 5_000_000      # bytes: heaviest image, and all the images of one theme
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


def check(readme: Path, root: Path, offline: bool) -> list[str]:
    text = readme.read_text(encoding="utf-8")
    code_free = re.sub(r"`[^`\n]*`", "", re.sub(r"```.*?```", "", text, flags=re.S))
    problems: list[str] = []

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
        if link.startswith(("http://", "https://")):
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
            problems += [f"broken link ({e}): {u}" for u, e in zip(web, pool.map(alive, web)) if e]
    print(f"{readme.relative_to(root.parent)}: {len(links)} links, "
          f"{visit['dark'] / 1e6:.2f} MB dark, {visit['light'] / 1e6:.2f} MB light, {len(problems)} problems")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", type=Path, nargs="?", default=Path("."))
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    root = a.repo.resolve()
    problems = [p for f in sorted(root.glob("README*.md")) for p in check(f, root, a.offline)]
    for p in problems:
        print("  ✗", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
