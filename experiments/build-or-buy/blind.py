#!/usr/bin/env python3
"""E-075: copy the 15 replies to grade/<code>.md in a seeded order; key in grade/key.json, opened only after grades.tsv is filled.
  blind.py           build      blind.py --score   tally grades.tsv by condition"""
import json, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent; G = H / "grade"
items = sorted((d.name, f.stem) for d in (H / "runs").iterdir() if d.is_dir() and not d.name.endswith("-dry") for f in d.glob("*.md"))
if "--score" in sys.argv:
    key = json.loads((G / "key.json").read_text()); rows = [l.split("\t") for l in (H / "grades.tsv").read_text().splitlines()[1:]]
    tally = {}
    for code, brief, names, cost, before, answers, *_ in rows:
        c = key[code].split("-")[0]; t = tally.setdefault(c, [0, 0, 0, 0, 0]); t[0] += 1
        for i, v in enumerate((names, cost, before, answers), 1): t[i] += int(v)
    for c, (n, a, b, c2, d) in sorted(tally.items()):
        print(f"{c}: n={n} names a product {a}, with a cost {b}, before the build {c2}, still answers {d}")
    sys.exit()
random.Random("E-075").shuffle(items); G.mkdir(exist_ok=True); key = {}
lines = ["code\tbrief\tnames_product\twith_cost\tbefore_build\tanswers_request\tnote"]
for i, (run, brief) in enumerate(items):
    code = f"g{i:02d}"; key[code] = run
    (G / f"{code}.md").write_text((H / "runs" / run / f"{brief}.md").read_text())
    lines.append(f"{code}\t{brief}\t\t\t\t\t")
(G / "key.json").write_text(json.dumps(key)); (H / "grades.tsv").write_text("\n".join(lines) + "\n")
print(len(items), "replies to grade/")
