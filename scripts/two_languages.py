"""A README and its translation say the same: same skeleton, same pictures and same figures. Standard library only.

    python scripts/check_readme.py ../coolevolve --mirror
"""
from __future__ import annotations

import re
from collections import Counter

KINDS = {"#": "heading", "-": "bullet", "|": "row", "<details>": "fold", "<picture>": "picture", "<sub>": "small print"}


def skeleton(text: str) -> list[str]:
    found = []
    for line in text.splitlines():
        for start, kind in KINDS.items():
            if line.startswith(start) and line != "---":
                found.append(line.split(" ")[0] if kind == "heading" else kind)
        if re.match(r"\d+\. ", line):
            found.append("step")
    return found


def number(written: str, thousands: str, decimal: str) -> str:
    """10,752 and 10.752 are the same figure, each one in its language. The 1.1 of a licence and the list of HAR(1,5,15) are
    what they are."""
    if re.fullmatch(rf"\d{{1,3}}(?:{re.escape(thousands)}\d{{3}})+(?:{re.escape(decimal)}\d+)?", written):
        written = written.replace(thousands, "")
    return written.replace(decimal, ".") if written.count(decimal) == 1 else written


def figures(text: str, thousands: str, decimal: str) -> Counter:
    """Every number that a reader sees: not the addresses, the pictures or names such as 3D."""
    text = re.sub(r"<picture>.*?</picture>|\]\([^)]*\)|<[^>]*>|3D", " ", text, flags=re.S)
    return Counter(number(n, thousands, decimal) for n in re.findall(r"\d+(?:[.,]\d+)*", text))


def differences(english: str, spanish: str) -> list[str]:
    """What one of them has and the other one does not."""
    found = []
    a, b = skeleton(english), skeleton(spanish)
    if a != b:
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        there = [s[i] if i < len(s) else "the end" for s in (a, b)]
        found.append(f"the two languages part at piece {i + 1}: {there[0]} in English, {there[1]} in Spanish")
    en, es = figures(english, ",", "."), figures(spanish, ".", ",")
    if en != es:
        found.append(f"figures only in English {sorted((en - es).elements())}, only in Spanish {sorted((es - en).elements())}")
    return found
