#!/usr/bin/env python3
"""E-073: map the user's A/B scores to R and R' with local/key.json and decide the predictions in design.md."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
key = json.loads((H / "local/key.json").read_text()); rt = json.loads((H / "ratings.json").read_text())
wins = {"overall": 0, "opening": 0, "diagrams": 0}
for co in ("wonderly", "webflow"):
    lab = {v: k for k, v in key[co].items()}  # arm -> label
    line = [co, "R'=" + lab["Rp"]]
    for q in wins:
        rp, r = rt[co][q][lab["Rp"]], rt[co][q][lab["R"]]
        wins[q] += rp > r; line.append(f"{q} R' {rp} vs R {r}")
    line.append("hand over: " + ("R'" if rt[co]["prefer"] == lab["Rp"] else "R"))
    print(" | ".join(line))
for q, w in wins.items():
    print(q, "R' above R in", w, "of 2")
