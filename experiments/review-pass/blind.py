#!/usr/bin/env python3
"""E-071: copy the 20 reviews to grade/<code>.md in a seeded random order, write grade/key.json (condition per code,
not to be opened until grades.tsv is written) and grades.tsv (code, brief id, issue, found_if, found = blank).
  blind.py            build the grading folder
  blind.py --score    read grades.tsv (found = 1 or 0) and the key, print found per condition and brief"""
import json, pathlib, random, sys
HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "grade"
briefs = {b["id"]: b for b in json.loads((HERE / "briefs.json").read_text())["briefs"]}
if "--score" in sys.argv:
    key = json.loads((G / "key.json").read_text()); rows = [l.split("\t") for l in (HERE / "grades.tsv").read_text().splitlines()[1:]]
    by = {}
    for code, bid, *_, found in rows: by.setdefault(bid, {})[key[code]] = int(found)
    for bid in briefs: print(bid, by[bid])
    for c in ("A", "R"): print(c, "found", sum(v[c] for v in by.values()), "of", len(by))
    sys.exit()
items = [(c, bid) for c in ("A", "R") for bid in briefs]
random.Random("E-071").shuffle(items)
G.mkdir(exist_ok=True); key = {}; lines = ["code\tbrief\tissue\tfound_if\tfound"]
for i, (c, bid) in enumerate(items):
    code = f"g{i:02d}"; key[code] = c
    (G / f"{code}.md").write_text((HERE / "runs" / c / f"{bid}.md").read_text())
    lines.append(f"{code}\t{bid}\t{briefs[bid]['issue']}\t{briefs[bid]['found_if']}\t")
(G / "key.json").write_text(json.dumps(key)); (HERE / "grades.tsv").write_text("\n".join(lines) + "\n")
print("wrote", len(items), "reviews to grade/")
