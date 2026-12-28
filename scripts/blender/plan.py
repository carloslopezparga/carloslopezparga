"""Split a render into jobs for GitHub Actions: prints the matrix as JSON.

    python scripts/blender/plan.py "line racks" both 8
"""
import json
import sys

scenes, theme, parts = sys.argv[1].split(), sys.argv[2], int(sys.argv[3])
themes = ["dark", "light"] if theme == "both" else [theme]
print(json.dumps({"include": [{"scene": s, "theme": t, "part": f"{k}/{parts}", "slot": k}
                              for s in scenes for t in themes for k in range(1, parts + 1)]}))
