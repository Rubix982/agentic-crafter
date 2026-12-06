#!/usr/bin/env python3
"""E-078 (T-005, follow-up to E-075): condition B (the system-design brain) on the same three briefs, one reply each,
with E-075's prompt, tools and SKILL.md unchanged, and caps sized from a pilot: b1-clinic first with a $2.50 cap, then
the others at max($1.50, 2 x the pilot's cost). One at a time; stops before a call once this run's total passes $4.
Writes runs/B2-1/<brief>.md and .json."""
import json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run import BRIEFS, PRE_B, ROOT  # E-075's briefs and brain prompt, unchanged
OUT = HERE / "runs" / "B2-1"

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in OUT.glob("*.json"))

def reply(brief, cap):
    f = OUT / f"{brief}.json"
    if f.exists(): return json.loads(f.read_text())
    if spent() > 4.0: sys.exit("stop: total passed $4")
    cmd = ["claude", "-p", PRE_B + BRIEFS[brief], "--bare", "--disable-slash-commands", "--model", "claude-opus-5-5",
           "--output-format", "json", "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence",
           "--allowedTools", "Bash(python3:*)", "Read", "--add-dir", str(ROOT / "system-design-brain"),
           "--append-system-prompt-file", str(ROOT / "system-design-brain/SKILL.md")]
    with tempfile.TemporaryDirectory(prefix="bb2-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1800)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
    f.write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
    (OUT / f"{brief}.md").write_text(log.get("result", ""))
    print(brief, log.get("total_cost_usd"), log.get("num_turns"), log.get("subtype"), len(log.get("permission_denials") or []), flush=True)
    return log

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    pilot = reply("b1-clinic", 2.50)
    cap = max(1.50, 2 * (pilot.get("total_cost_usd") or 1.0))
    print("cap:", round(cap, 2), flush=True)
    for b in ("b3-fleet", "b5-foodbank"):
        reply(b, cap)
