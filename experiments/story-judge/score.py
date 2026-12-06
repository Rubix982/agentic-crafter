#!/usr/bin/env python3
"""E-081: map the user's A/B scores to R' (as rated in E-073) and R''' (story body) with local/key.json,
and decide prediction 1 in design.md (R''' above R' on 'reasons' for both companies)."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
key = json.loads((H / "local/key.json").read_text()); rt = json.loads((H / "ratings.json").read_text())
qs = ("overall", "reasons", "effort"); wins = dict.fromkeys(qs, 0); ties = dict.fromkeys(qs, 0)
for co in ("wonderly", "webflow"):
    lab = {v: k for k, v in key[co].items()}  # arm -> label
    line = [co, "R'''=" + lab["Rs"]]
    for q in qs:
        s, p = rt[co][q][lab["Rs"]], rt[co][q][lab["Rp"]]
        wins[q] += s > p; ties[q] += s == p; line.append(f"{q} R''' {s} vs R' {p}")
    line.append("hand over: " + ("R'''" if rt[co]["prefer"] == lab["Rs"] else "R'"))
    print(" | ".join(line))
for q in qs:
    print(f"{q}: R''' above R' in {wins[q]} of 2, tied in {ties[q]}")
w = wins["reasons"]
print("prediction 1:", "holds (both)" if w == 2 else "fails (neither)" if w == 0 else "mixed (one)")
