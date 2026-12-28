"""What CodeQL finds is read as it should: the worst first, what the code accepts left out, and serious means red."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("sarif", Path(__file__).resolve().parents[1] / "scripts" / "sarif.py")
sarif = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sarif)


def results(*severities: float, accepted: float | None = None) -> dict:
    rules = [{"id": f"rule-{s}", "properties": {"security-severity": str(s)}} for s in severities]
    place = [{"physicalLocation": {"artifactLocation": {"uri": "src/a.py"}, "region": {"startLine": 7}}}]
    found = [{"ruleId": f"rule-{s}", "message": {"text": "Something.\nMore."}, "locations": place,
              **({"suppressions": [{"kind": "inSource"}]} if s == accepted else {})} for s in severities]
    return {"runs": [{"tool": {"driver": {"rules": rules[:1]}, "extensions": [{"rules": rules[1:]}]}, "results": found}]}


class Sarif(unittest.TestCase):
    def run_on(self, *files: dict) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()) as out:
            for i, file in enumerate(files):
                Path(folder, f"{i}.sarif").write_text(json.dumps(file), "utf-8")
            return sarif.main(Path(folder)), out.getvalue()

    def test_the_worst_comes_first(self):
        found = sarif.findings(results(3.1, 9.8, 5))
        self.assertEqual([severity for severity, *_ in found], [9.8, 5, 3.1])
        self.assertEqual(found[0][1:], ("rule-9.8", "src/a.py:7", "Something."))

    def test_serious_is_red_and_the_rest_is_told(self):
        self.assertEqual(self.run_on(results(7.8))[0], 1)
        code, said = self.run_on(results(5.0))
        self.assertEqual(code, 0)
        self.assertIn("src/a.py:7", said)

    def test_what_the_code_accepts_does_not_count(self):
        self.assertEqual(self.run_on(results(9.0, accepted=9.0)), (0, "Nothing found.\n"))

    def test_no_results_is_not_good_news(self):
        self.assertEqual(self.run_on()[0], 1)


if __name__ == "__main__":
    unittest.main()
