#!/usr/bin/env python3
"""E-035 retrieval part: run the company brain's search on each brief's text; report where the gold cards rank (top 10 shown)."""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
LOOKUP = HERE.parents[1] / "company-brain" / "lookup.py"
top3 = 0; links = found5 = 0
for b in json.loads((HERE / "briefs.json").read_text())["briefs"]:
    out = subprocess.run([sys.executable, str(LOOKUP), "search", b["text"]], capture_output=True, text=True).stdout
    ids = [l.split(" | ")[0].strip() for l in out.splitlines() if " | " in l]
    ranks = {g: (ids.index(g) + 1 if g in ids else None) for g in b["gold"]}
    top3 += any(r and r <= 3 for r in ranks.values())
    links += len(ranks); found5 += sum(1 for r in ranks.values() if r and r <= 5)
    print(f"{b['id']:18} gold ranks {ranks}   top 3: {ids[:3]}")
print(f"briefs with a gold card in the top 3: {top3}/6; gold links in the top 5: {found5}/{links}")
