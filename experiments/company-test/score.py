#!/usr/bin/env python3
"""E-035: score answers against the frozen rubric in briefs.json.

  score.py runs/<run>/              every <brief>-<cond>.md in the folder
Prints, per brief and condition, classic points hit (of 3) and brain points hit (of 4),
then the mean per condition. A point counts if any of its regexes matches (case-insensitive)."""
import json, pathlib, re, sys, statistics
HERE = pathlib.Path(__file__).resolve().parent
B = {b["id"]: b for b in json.loads((HERE / "briefs.json").read_text())["briefs"]}

def hits(text, points):
    return {name: any(re.search(p, text, re.I) for p in pats) for name, pats in points.items()}

def main(folder):
    rows = {}
    for f in sorted(pathlib.Path(folder).glob("*.md")):
        bid, cond = f.stem.rsplit("-", 1)
        t = f.read_text()
        c, b = hits(t, B[bid]["classic"]), hits(t, B[bid]["brain"])
        rows.setdefault(cond, []).append((sum(c.values()), sum(b.values())))
        print(f"{bid:18} {cond}  classic {sum(c.values())}/3  brain {sum(b.values())}/4  words {len(t.split())}  "
              f"brain hit: {', '.join(k for k, v in b.items() if v) or '-'}")
    for cond, r in sorted(rows.items()):
        print(f"mean {cond}: classic {statistics.mean(x for x, _ in r):.2f}  brain {statistics.mean(y for _, y in r):.2f}  (n={len(r)})")

if __name__ == "__main__":
    main(sys.argv[1])
