#!/usr/bin/env python3
"""E-071 (T-015): review ten diffs, each with one seeded design problem, plain (A) or with the coding brain and a
review pass (R: skill-r.md, the live SKILL.md plus a "Reviewing a change" section). One answer per diff and condition,
run one at a time; stops when the running total passes --stop.

  run.py --cond A|R [--budget 0.25] [--stop 5.0] [--dry-run]
Writes runs/<cond>/<id>.md and .json (CLI log, local paths removed)."""
import argparse, json, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BRAIN = ROOT / "coding-styles-brain"
TAIL = "\n\nReview this change as an experienced software engineer, in at most 400 words."
PRE = {"A": "", "R": (f"Before answering, consult the coding-styles brain, a set of cards on coding decisions: run `python3 {BRAIN / 'lookup.py'} index`, "
                      f"then `python3 {BRAIN / 'lookup.py'} show <id>` for the cards that bear on this code, and follow its workflow. Then answer. ")}

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in (HERE / "runs").glob("[AR]/*.json"))

def main():
    a = argparse.ArgumentParser(); a.add_argument("--cond", choices=list(PRE), required=True)
    a.add_argument("--budget", type=float, default=0.25); a.add_argument("--stop", type=float, default=5.0)
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--dry-run", action="store_true")
    o = a.parse_args()
    out = HERE / "runs" / (o.cond + ("-dry" if o.dry_run else "")); out.mkdir(parents=True, exist_ok=True)
    for b in json.loads((HERE / "briefs.json").read_text())["briefs"]:
        if not o.dry_run and spent() > o.stop:
            print("stop: total passed", o.stop); return
        prompt = PRE[o.cond] + b["text"] + TAIL
        if o.dry_run:
            log = {"dry_run": True, "prompt": prompt, "result": f"(stub {b['id']} {o.cond})"}
        else:
            cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                   "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
            if o.cond == "R":
                cmd += ["--allowedTools", "Bash(python3:*)", "Read", "--add-dir", str(BRAIN),
                        "--append-system-prompt-file", str(HERE / "skill-r.md")]
            with tempfile.TemporaryDirectory(prefix="rp-") as ws:
                r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1200)
            try: log = json.loads(r.stdout)
            except json.JSONDecodeError: log = {"error": "no json", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
        (out / f"{b['id']}.json").write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
        (out / f"{b['id']}.md").write_text(log.get("result", ""))
        print(b["id"], o.cond, log.get("total_cost_usd"), log.get("num_turns"), len(log.get("permission_denials") or []), flush=True)

if __name__ == "__main__":
    main()
