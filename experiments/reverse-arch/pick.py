#!/usr/bin/env python3
"""E-054: eligible YC companies in the frozen order (design-e054.md). Reads sources/yc/all.json, writes sources/yc/order.json.
Run with python3 -I (the dataset is downloaded material)."""
import json, pathlib, random, re
HERE = pathlib.Path(__file__).resolve().parent
BATCHES = {f"{s} {y}" for y in (2025, 2026) for s in ("Winter", "Spring", "Summer", "Fall")}
EXCL = re.compile(r"developer tools|infrastructure|databases|devops|cloud", re.I)
d = json.loads((HERE / "sources/yc/all.json").read_text())
ok = []
for c in d:
    words = " ".join([c.get("industry") or "", c.get("subindustry") or ""] + list(c.get("industries") or []) + list(c.get("tags") or []))
    if c.get("batch") in BATCHES and c.get("status") == "Active" and not EXCL.search(words) and "character.ai" not in (c.get("website") or "").lower():
        ok.append({k: c.get(k) for k in ("slug", "name", "website", "batch", "one_liner", "isHiring", "team_size")})
ok.sort(key=lambda c: c["slug"]); random.Random("E-054").shuffle(ok)
(HERE / "sources/yc/order.json").write_text(json.dumps(ok, indent=1))
print(len(ok), "eligible;", sum(1 for c in ok[:60] if c["isHiring"]), "of the first 60 flagged hiring")
