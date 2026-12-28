"""The profile says the same in both languages: README.md and README.es.md have the same skeleton, the same pictures,
the same figures and, once each address is translated, the same links."""
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EN, ES = ((ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "README.es.md"))
GITHUB, FORGE = "https://github.com/carloslopezparga", "https://motionforge-gamma.vercel.app"
# What each address is called in the Spanish one, where it has another name.
PAIRS = {
    "README.es.md": "README.md",
    "#at-prophero": "#en-prophero",
    "#projects": "#proyectos",
    f"{GITHUB}/coolevolve": f"{GITHUB}/coolevolve/blob/main/README.es.md",
    f"{GITHUB}/coolevolve/blob/main/docs/PROJECT.en.md": f"{GITHUB}/coolevolve/blob/main/docs/PROJECT.md",
    f"{GITHUB}/handover-demo": f"{GITHUB}/handover-demo/blob/main/README.es.md",
    f"{GITHUB}/oleacarb-project": f"{GITHUB}/oleacarb-project/blob/main/README.es.md",
    f"{FORGE}/workshop/making-of": f"{FORGE}/taller/como-se-hace",
    "https://oleacarb.vercel.app/en": "https://oleacarb.vercel.app",
    "https://oleacarb.vercel.app/en#simulador": "https://oleacarb.vercel.app/#simulador",
}


def links(text: str) -> list[str]:
    return [a or b for a, b in re.findall(r'\]\(([^)\s]+)\)|<a href="([^"]+)"', text)]


def in_spanish(url: str) -> str:
    return PAIRS.get(url) or url.replace(f"{FORGE}/workshop", f"{FORGE}/taller").replace(f"{FORGE}/gallery", f"{FORGE}/galeria")


def figures(text: str, thousands: str, decimal: str) -> Counter:
    """Every number that a reader sees: not the addresses, the pictures or names such as 3D."""
    text = re.sub(r"<picture>.*?</picture>|\]\([^)]*\)|<[^>]*>|3D", " ", text, flags=re.S)
    found = re.findall(r"\d+(?:[.,]\d+)*", text)
    return Counter(n.replace(thousands, "").replace(decimal, ".") for n in found)


def skeleton(text: str) -> list[str]:
    kinds = {"#": "heading", "-": "bullet", "|": "row", "<details>": "fold", "<picture>": "picture", "<sub>": "small print"}
    found = []
    for line in text.splitlines():
        for start, kind in kinds.items():
            if line.startswith(start) and line != "---":
                found.append(line.split(" ")[0] if kind == "heading" else kind)
    return found


class TwoLanguages(unittest.TestCase):
    maxDiff = None

    def test_the_same_skeleton(self):
        self.assertEqual(skeleton(EN), skeleton(ES))

    def test_the_same_pictures(self):
        pictures = r'(?:srcset|src)="([^"]+)"'
        self.assertEqual(re.findall(pictures, EN), re.findall(pictures, ES))

    def test_the_same_links(self):
        self.assertEqual([in_spanish(url) for url in links(EN)], links(ES))

    def test_the_same_figures(self):
        self.assertEqual(figures(EN, ",", "."), figures(ES, ".", ","))

    def test_every_picture_is_described_in_its_own_language(self):
        english, spanish = (re.findall(r'alt="([^"]+)"', text) for text in (EN, ES))
        self.assertEqual(len(english), len(spanish))
        self.assertFalse(set(english) & set(spanish))


if __name__ == "__main__":
    unittest.main()
