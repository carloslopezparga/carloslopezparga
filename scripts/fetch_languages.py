"""Refresh scripts/data/languages.json from the GitHub API (bytes per language, public repos).

Runs in GitHub Actions with GITHUB_TOKEN; works unauthenticated too (lower rate limit).
"""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

USER = "carloslopezparga"
OUT = Path(__file__).parent / "data" / "languages.json"


def get(url: str):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": f"{USER}-profile"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner")
    data = {}
    for r in repos:
        if r["fork"] or r["archived"] or r["private"] or r["name"] == USER:
            continue
        langs = get(r["languages_url"])
        if langs:
            data[r["name"]] = langs
    if not data:
        raise SystemExit("no language data returned; keeping the previous file")
    OUT.write_text(json.dumps({"fetched": date.today().isoformat(), "repos": data}, indent=2) + "\n")
    print(f"{len(data)} repos -> {OUT}")


if __name__ == "__main__":
    main()
