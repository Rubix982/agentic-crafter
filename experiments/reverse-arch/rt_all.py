#!/usr/bin/env python3
"""E-062: the shipped round trip (crafter) for the eight companies without one, same prompt as E-060's R arm. Writes runs/roundtrip-all/<slug>.md."""
import json, sys
from common import HERE, claude, clean, selected
from rt_test import BRAINS, OUT as RT, SPEC, R_STEPS, inputs, indexes
OUT = HERE / "runs" / "roundtrip-all"; OUT.mkdir(parents=True, exist_ok=True)
skills = RT / "_three-skills.md"
def total():
    return sum((json.loads(f.read_text()).get("total_cost_usd") or 0) for f in OUT.glob("*.json"))
for c in selected():
    s = c["slug"]
    if s in ("wonderly", "webflow") or (OUT / f"{s}.json").exists(): continue
    if total() > 14: sys.exit("E-062 cost cap reached")
    prompt = inputs(s) + indexes() + "\n" + R_STEPS.format(sd=BRAINS[0], cs=BRAINS[1], co=BRAINS[2]) + SPEC
    extra = ["--tools", "Bash", "--allowedTools", "Bash(python3:*)"] + sum((["--add-dir", str(b)] for b in BRAINS), []) + ["--append-system-prompt-file", str(skills)]
    log = claude(prompt, "claude-opus-5-5", 3.00, extra, timeout=2400)
    (OUT / f"{s}.json").write_text(clean(log)); (OUT / f"{s}.md").write_text(log.get("result", ""))
    r = log.get("result", "")
    print(s, log.get("total_cost_usd"), log.get("subtype"), log.get("num_turns"), len(log.get("permission_denials") or []),
          "markers" if "=== FIRST RELEASE DESIGN ===" in r and "=== END ===" in r else "NO MARKERS", flush=True)
print(f"E-062 total ${total():.2f}")
