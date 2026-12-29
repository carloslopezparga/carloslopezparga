"""The profile says the same in both languages: README.md and README.es.md have the same skeleton, the same pictures,
the same figures and, once each address is translated, the same links."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from two_languages import differences, figures, number, skeleton  # noqa: E402

EN, ES = ((ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "README.es.md"))
GITHUB, FORGE = "https://github.com/carloslopezparga", "https://motionforge-gamma.vercel.app"
# What each address is called in the Spanish one, where it has another name.
REPOS = ("coolevolve", "job-hunt-copilot", "quant-vol-stack", "motionforge", "oleacarb-project", "handover-demo")
STORIES = ("coolevolve", "job-hunt-copilot", "quant-vol-stack", "motionforge", "oleacarb-project")
ENGINE = {"the-first-run": "la-primera-tanda", "what-counts-as-better": "qué-cuenta-como-mejor",
          "what-it-does-not-show": "lo-que-no-demuestra", "against-the-networks": "frente-a-las-redes"}
PAIRS = {
    "README.es.md": "README.md",
    "#at-prophero": "#en-prophero",
    "#projects": "#proyectos",
    **{f"{GITHUB}/{repo}": f"{GITHUB}/{repo}/blob/main/README.es.md" for repo in REPOS},
    **{f"{GITHUB}/{repo}/blob/main/docs/CASE_STUDY.md": f"{GITHUB}/{repo}/blob/main/docs/CASE_STUDY.es.md" for repo in STORIES},
    f"{GITHUB}/coolevolve/blob/main/docs/PROJECT.en.md": f"{GITHUB}/coolevolve/blob/main/docs/PROJECT.md",
    **{f"{GITHUB}/coolevolve/blob/main/engine/README.md#{en}": f"{GITHUB}/coolevolve/blob/main/engine/README.es.md#{es}"
       for en, es in ENGINE.items()},
    f"{FORGE}/workshop/making-of": f"{FORGE}/taller/como-se-hace",
    "https://oleacarb.vercel.app/en": "https://oleacarb.vercel.app",
    "https://oleacarb.vercel.app/en#simulador": "https://oleacarb.vercel.app/#simulador",
}


def links(text: str) -> list[str]:
    return [a or b for a, b in re.findall(r'\]\(([^)\s]+)\)|<a href="([^"]+)"', text)]


def in_spanish(url: str) -> str:
    url = url.replace("?lang=en", "?lang=es")
    return PAIRS.get(url) or url.replace(f"{FORGE}/workshop", f"{FORGE}/taller").replace(f"{FORGE}/gallery", f"{FORGE}/galeria")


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

    def test_a_figure_in_each_language(self):
        self.assertEqual(number("10,752", ",", "."), number("10.752", ".", ","))
        self.assertEqual(number("13.59", ",", "."), number("13,59", ".", ","))
        self.assertEqual(number("1.1", ".", ","), "1.1")            # a version, not eleven
        self.assertEqual(number("1,5,15", ".", ","), number("1,5,15", ",", "."))        # a list, not a figure

    def test_it_says_what_is_missing(self):
        self.assertEqual(differences("# A\n- 1.5 kg\n", "# A\n- 1,5 kg\n"), [])
        self.assertIn("piece 2: bullet in English, the end in Spanish", differences("# A\n- one\n", "# A\n")[0])
        self.assertIn("only in English ['7'], only in Spanish ['8']", differences("7 days", "8 días")[0])

    def test_every_picture_is_described_in_its_own_language(self):
        english, spanish = (re.findall(r'alt="([^"]+)"', text) for text in (EN, ES))
        self.assertEqual(len(english), len(spanish))
        self.assertFalse(set(english) & set(spanish))


if __name__ == "__main__":
    unittest.main()
