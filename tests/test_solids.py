"""The machines as solids: one for each scene the page about them offers, whole, and light enough for GitHub's viewer."""
import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "scripts" / "blender" / "README.md"
FOLDER = ROOT / "assets" / "solids"


class Solids(unittest.TestCase):
    def setUp(self):
        self.linked = re.findall(r"\[`(\w+)`\]\(\.\./\.\./assets/solids/(\w+)\.stl\)", PAGE.read_text(encoding="utf-8"))

    def test_the_page_links_to_every_one(self):
        self.assertTrue(self.linked)
        self.assertEqual(sorted(file for _, file in self.linked), sorted(p.stem for p in FOLDER.glob("*.stl")))
        for name, file in self.linked:
            self.assertEqual(name, file)
            self.assertTrue((ROOT / "scripts" / "blender" / "scenes" / f"{name}.py").exists(), name)

    def test_they_are_whole(self):
        for path in FOLDER.glob("*.stl"):
            with self.subTest(path.stem):
                raw = path.read_bytes()
                self.assertTrue(raw.startswith(f"{path.stem}, by ".encode()), "made from another scene")
                self.assertEqual(len(raw), 84 + 50 * struct.unpack_from("<I", raw, 80)[0])
                self.assertLess(len(raw), 2_000_000)


if __name__ == "__main__":
    unittest.main()
