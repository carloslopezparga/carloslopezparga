"""The checker has to notice what it says it notices.   python -m unittest discover -s tests"""
import contextlib
import functools
import http.server
import io
import sys
import tempfile
import threading
import unittest
import unittest.mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_readme import check, documents, same, twins  # noqa: E402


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

    def test_its_own_workflows_are_looked_for_in_the_folder(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / ".github" / "workflows" / "new.yml").write_text("name: new")
            page = "https://github.com/someone/repo/actions/workflows/"
            (root / "README.md").write_text(f"# T\n\n[a]({page}new.yml) [b]({page}gone.yml)\n")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(check(root / "README.md", root, False), [f"missing workflow: {page}gone.yml"])

    def test_the_pages_of_the_project_are_looked_for_in_the_copy(self):
        """A page that this change adds is not published yet: it has to be in the copy that is running here."""
        from check_readme import own_page
        own = ("https://site.example", "http://localhost:3000")
        self.assertEqual(own_page("https://site.example/en#top", own), "http://localhost:3000/en#top")
        self.assertEqual(own_page("https://site.example", own), "http://localhost:3000")
        self.assertEqual(own_page("https://site.example.org/en", own), "https://site.example.org/en")
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            (root / "web").mkdir(parents=True)
            (root / "web" / "new.html").write_text("new")
            (root / "README.md").write_text("# T\n\n[a](https://site.example/new.html#x) [b](https://site.example/gone.html)\n")
            handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root / "web"))
            handler.log_message = handler.func.log_message = lambda *_: None
            with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
                threading.Thread(target=server.serve_forever, daemon=True).start()
                with contextlib.redirect_stdout(io.StringIO()):
                    found = check(root / "README.md", root, False, (own[0], f"http://127.0.0.1:{server.server_port}"))
                server.shutdown()
        self.assertEqual(found, ["broken link (404): https://site.example/gone.html"])

    def test_a_busy_server_gets_time_and_each_page_is_asked_for_once(self):
        asked = []

        class Busy(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                asked.append(self.path)
                self.send_response(503 if self.path == "/down" or asked.count(self.path) < 3 else 200)
                self.end_headers()

            def log_message(self, *_):
                pass

        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Busy) as server, tempfile.TemporaryDirectory() as d:
            threading.Thread(target=server.serve_forever, daemon=True).start()
            root, site = Path(d), f"http://127.0.0.1:{server.server_port}"
            (root / "README.md").write_text(f"# T\n\n[a]({site}/page#one) [b]({site}/page#two) [c]({site}/down)\n")
            with unittest.mock.patch("check_readme.PAUSES", [0, 0, 0, 0]), contextlib.redirect_stdout(io.StringIO()):
                found = check(root / "README.md", root, offline=False)
            server.shutdown()
        self.assertEqual(found, [f"broken link (503): {site}/down"])
        self.assertEqual((asked.count("/page"), asked.count("/down")), (3, 4))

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

    def test_code_on_a_phone(self):
        code = GOOD + "\n```bash\n{}\n```\n"
        self.assertEqual(self.problems(code.format("# a comment on its own line\nnpm run dev -- \\\n  --open")), "")
        self.assertIn("line of code of 40", self.problems(code.format("npm run dev      # http://localhost:3000")))

    def test_tables_on_a_phone(self):
        """Words can go to the next line; long names, paths and many columns cannot."""
        table = "\n| A | B |\n| - | - |\n| 1 | {} |\n"
        self.assertEqual(self.problems(GOOD + table.format("many short words " * 30)), "")
        self.assertIn("too wide for a phone", self.problems(GOOD + table.format("`src/a_folder/with_a_long_name.py`")))
        self.assertIn("too wide for a phone", self.problems(GOOD + "\n" + "| Column " * 8 + "|\n" + "| - " * 8 + "|\n"))

    def test_the_rest_of_the_documents(self):
        """Their links and their pictures are looked at. Their tables and their code can be as wide as they need."""
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "repo"
            pages = {
                "README.md": "# T\n",
                "docs/a.md": "# A\n\n[back](../README.md) [gone](b.md)\n\n<img src='x.webp'>\n\n```\n" + "x" * 80 + "\n```\n",
                "docs/plan.md": "# Plan\n\n- 1,500 days\n", "docs/plan.es.md": "# Plan\n\n- 1.500 días\n",
                "docs/idea.md": "# Idea\n\n- 2 días\n", "docs/idea.en.md": "# Idea\n\n- 3 days\n",
                "node_modules/other/README.md": "[x](gone.md)\n", ".hidden/notes.md": "[x](gone.md)\n",
            }
            for name, text in pages.items():
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text(text, encoding="utf-8")
            names = [str(p.relative_to(root).as_posix()) for p in documents(root)]
            self.assertEqual(names, [n for n in sorted(pages) if n.startswith(("README", "docs/"))])
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(check(root / "docs" / "a.md", root, True),
                                 ["image without a useful alt: <img src='x.webp'>", "missing file: b.md"])
            found = {spanish.name: same(english, spanish) for english, spanish in twins(root)}
            self.assertEqual(found["plan.es.md"], [])
            self.assertIn("only in English ['3'], only in Spanish ['2']", found["idea.md"][0])

    def test_the_real_loops_are_read(self):
        """The hand-made AVIF of these tests has to match how real ones are written."""
        from check_readme import loop_problem
        loops = sorted((ROOT / "assets").glob("*/*.avif"))
        self.assertTrue(loops)
        for loop in loops:
            self.assertIsNone(loop_problem(loop), loop.name)


if __name__ == "__main__":
    unittest.main()
