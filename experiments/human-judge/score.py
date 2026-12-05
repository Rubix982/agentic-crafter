#!/usr/bin/env python3
"""E-067: map the user's blind ratings to arms with the local key and decide the four comparisons (design.md)."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
key = json.loads((H / "local/key.json").read_text()); r = json.loads((H / "ratings.json").read_text())
out, wins = [], 0
for co in ("wonderly", "webflow"):
    lab2arm = key[co]; arm2lab = {a: l for l, a in lab2arm.items()}
    sc = {lab2arm[l]: s for l, s in r[co]["scores"].items()}; best = lab2arm[r[co]["best"]]
    out.append(f"{co}: labels {lab2arm}; scores R {sc['R']}, P {sc['P']}, C {sc['C']}; best {best}")
    for other in ("P", "C"):
        if sc["R"] != sc[other]: w = "R" if sc["R"] > sc[other] else other
        else: w = "R" if best == "R" else (other if best == other else "tie")
        wins += w == "R"; out.append(f"   R vs {other}: {w}" + (" (tie on score, decided by best pick)" if sc["R"] == sc[other] else ""))
out.append(f"R picked in {wins} of 4 comparisons (Claude judges: 4 of 4)")
print("\n".join(out)); (H / "result.txt").write_text("\n".join(out) + "\n")
