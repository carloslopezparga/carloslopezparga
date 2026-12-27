"""The checker has to notice what it says it notices.   python -m unittest discover -s tests"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_readme import check  # noqa: E402


def avif(frames: int, alpha: bool = False) -> bytes:
    """Only the parts of the file the checker reads."""
    sizes = b"stsz" + bytes(4) + bytes(4) + frames.to_bytes(4, "big")
    return b"\0\0\0\x1cftypavis" + sizes + (b"urn:mpeg:mpegB:cicp:systems:auxiliary:alpha" if alpha else b"") + bytes(64)


PICTURE = """<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="a-light.webp">
  <source type="image/avif" srcset="a-light.avif">
  <img src="a-light.webp" alt="A machine that sorts letters">
</picture>
"""
GOOD = f"# Title\n\n{PICTURE}\n## Part\n\nSee [the part](#part) and [the notes](notes.md).\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n"


class Checker(unittest.TestCase):
    def problems(self, text: str, **files: bytes) -> str:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            root.mkdir()
            content = {"README.md": text.encode(), "notes.md": b"# Notes\n", "a-light.webp": b"x", "a-light.avif": avif(60)}
            content |= {k.replace("__", "."): v for k, v in files.items()}
            for name, data in content.items():
                (root / name).write_bytes(data)
            with contextlib.redirect_stdout(io.StringIO()):
                return "\n".join(check(root / "README.md", root, offline=True))

    def test_a_good_readme_has_no_problems(self):
        self.assertEqual(self.problems(GOOD), "")

    def test_links(self):
        self.assertIn("missing file: other.md", self.problems(GOOD + "[x](other.md)"))
        self.assertIn("missing section: #nowhere", self.problems(GOOD + "[x](#nowhere)"))
        self.assertIn("missing section: notes.md#nowhere", self.problems(GOOD + "[x](notes.md#nowhere)"))

    def test_alternative_text(self):
        self.assertIn("useful alt", self.problems(GOOD.replace("A machine that sorts letters", "img")))
        self.assertIn("useful alt", self.problems(GOOD.replace(' alt="A machine that sorts letters"', "")))

    def test_loops(self):
        still = '  <source media="(prefers-reduced-motion: reduce)" srcset="a-light.webp">\n'
        self.assertIn("without a still version", self.problems(GOOD.replace(still, "")))
        self.assertIn("does not move", self.problems(GOOD, **{"a-light__avif": avif(1)}))
        self.assertIn("black box", self.problems(GOOD, **{"a-light__avif": avif(60, alpha=True)}))

    def test_weight(self):
        self.assertIn("weighs 0.8 MB", self.problems(GOOD, **{"a-light__avif": avif(60) + bytes(800_000)}))

    def test_layout(self):
        self.assertIn("skips a level", self.problems(GOOD + "\n#### Deep\n"))
        self.assertIn("without a name", self.problems(GOOD.replace("| A | B |", "| | B |")))
        self.assertIn("line of code", self.problems(GOOD + "\n```bash\n" + "x" * 97 + "\n```\n"))

    def test_tables_on_a_phone(self):
        """Words can go to the next line; long names, paths and many columns cannot."""
        table = "\n| A | B |\n| - | - |\n| 1 | {} |\n"
        self.assertEqual(self.problems(GOOD + table.format("many short words " * 30)), "")
        self.assertIn("too wide for a phone", self.problems(GOOD + table.format("`src/a_folder/with_a_long_name.py`")))
        self.assertIn("too wide for a phone", self.problems(GOOD + "\n" + "| Column " * 8 + "|\n" + "| - " * 8 + "|\n"))

    def test_the_real_loops_are_read(self):
        """The hand-made AVIF of these tests has to match how real ones are written."""
        from check_readme import loop_problem
        loops = sorted((ROOT / "assets").glob("*/*.avif"))
        self.assertTrue(loops)
        for loop in loops:
            self.assertIsNone(loop_problem(loop), loop.name)


if __name__ == "__main__":
    unittest.main()
