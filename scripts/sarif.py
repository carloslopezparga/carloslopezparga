"""What CodeQL found, in words. Exit code 1 if something is serious.

    python scripts/sarif.py folder-with-the-results
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

SERIOUS = 7.0           # of 10, on the scale of the advisories: "high" starts there


def findings(sarif: dict) -> list[tuple[float, str, str, str]]:
    """(severity, rule, where, message), the worst first. Results a comment in the code accepts are left out."""
    found = []
    for run in sarif["runs"]:
        parts = [run["tool"]["driver"], *run["tool"].get("extensions", [])]
        rules = {rule["id"]: rule for part in parts for rule in part.get("rules", [])}
        for result in run["results"]:
            if any(s.get("status", "accepted") == "accepted" for s in result.get("suppressions", [])):
                continue
            place = result["locations"][0]["physicalLocation"]
            where = f'{place["artifactLocation"]["uri"]}:{place.get("region", {}).get("startLine", 1)}'
            severity = float(rules.get(result["ruleId"], {}).get("properties", {}).get("security-severity", 0))
            found.append((severity, result["ruleId"], where, result["message"]["text"].split("\n")[0]))
    return sorted(found, reverse=True)


def main(folder: Path) -> int:
    found = [one for file in sorted(folder.rglob("*.sarif")) for one in findings(json.loads(file.read_text("utf-8")))]
    if not list(folder.rglob("*.sarif")):
        print("There are no results to read.")
        return 1
    print(f"{len(found)} findings." if found else "Nothing found.")
    for severity, rule, where, message in found:
        print(f"- **{severity:g}** `{rule}` {where}: {message[:200]}")
    return int(any(severity >= SERIOUS for severity, *_ in found))


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
