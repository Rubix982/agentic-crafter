#!/usr/bin/env python3
"""E-063 step 3: full-support rate by claim class over checked claims (design.md)."""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
tags = {(r["file"], r["id"]): r["tags"] for r in csv.DictReader(open(HERE / "claims.tsv"), delimiter="\t")}
rows = [(tags[(r["file"], r["id"])], r["outcome"]) for r in csv.DictReader(open(HERE / "outcomes.tsv"), delimiter="\t") if r["outcome"] != "unchecked"]
def rate(sel):
    xs = [o for t, o in rows if sel(t)]; s = sum(o == "supported" for o in xs)
    return f"{s}/{len(xs)} = {s / len(xs):.3f}" if xs else "n/a"
out = [f"checked claims: {len(rows)}",
       f"rule only:                      {rate(lambda t: t == 'rule')}",
       f"figure, term or attribution:    {rate(lambda t: t != 'rule')}",
       f"  figure (any):                 {rate(lambda t: 'figure' in t)}",
       f"  term (any):                   {rate(lambda t: 'term' in t)}",
       f"  attribution (any):            {rate(lambda t: 'attribution' in t)}"]
print("\n".join(out)); (HERE / "result.txt").write_text("\n".join(out) + "\n")
