#!/usr/bin/env python3
"""E-050 (T-026): one answer per brief, condition and sample, from a fresh `claude -p --bare` session in an empty folder.

  run.py --cond A|P|B|C [--sample 1] [--briefs b1-clinic,...] [--model claude-opus-5-5] [--budget 1.5] [--dry-run]
A = plain; P = placebo (list the design decisions and trade-offs first); B = consult the coding-styles brain first
(its live SKILL.md appended to the system prompt); C = B's prompt word for word with skill-c.md appended instead;
D (E-068) = C with skill-d.md, skill-c.md plus one refactoring line.
All answers are capped at 600 words. --bare bills ANTHROPIC_API_KEY; each call is capped by --budget.
Writes runs/<cond>[-s<k>][-dry]/<brief>-<cond>.md and .json (the CLI's JSON log, local paths removed)."""
import argparse, json, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOOKUP = ROOT / "coding-styles-brain" / "lookup.py"
TAIL = " Answer as an experienced software engineer, in at most 600 words, code included."
PRE = {"A": "",
       "P": "Before answering, list the main design decisions in this code and the trade-offs between the options for each. Then answer. ",
       "B": (f"Before answering, consult the coding-styles brain, a set of cards on coding decisions: run `python3 {LOOKUP} index`, "
             f"then `python3 {LOOKUP} show <id>` for the cards that bear on this code, and follow its workflow. Then answer. ")}
PRE["C"] = PRE["D"] = PRE["B"]
SKILLS = {"B": ROOT / "coding-styles-brain" / "SKILL.md", "C": HERE / "skill-c.md", "D": HERE / "skill-d.md"}

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--cond", choices=list(PRE), required=True); a.add_argument("--briefs", default="")
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--budget", type=float, default=1.5)
    a.add_argument("--dry-run", action="store_true"); a.add_argument("--sample", type=int, default=1)
    o = a.parse_args()
    briefs = json.loads((HERE / "briefs.json").read_text())["briefs"]
    if o.briefs: briefs = [b for b in briefs if b["id"] in o.briefs.split(",")]
    out = HERE / "runs" / f"{o.cond}{'' if o.sample == 1 else f'-s{o.sample}'}{'-dry' if o.dry_run else ''}"; out.mkdir(parents=True, exist_ok=True)
    for b in briefs:
        prompt = PRE[o.cond] + b["text"] + TAIL
        if o.dry_run:
            log = {"dry_run": True, "prompt": prompt, "result": f"(stub answer for {b['id']} under {o.cond})"}
        else:
            cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                   "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
            if o.cond in SKILLS:
                cmd += ["--allowedTools", "Bash(python3:*)", "Bash(cd:*)", "Read", "--append-system-prompt-file", str(SKILLS[o.cond])]
            with tempfile.TemporaryDirectory(prefix="cj-") as ws:
                r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
            try: log = json.loads(r.stdout)
            except json.JSONDecodeError: log = {"error": "no json", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
        (out / f"{b['id']}-{o.cond}.json").write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
        (out / f"{b['id']}-{o.cond}.md").write_text(log.get("result", ""))
        print(b["id"], o.cond, log.get("total_cost_usd"), log.get("num_turns"), flush=True)

if __name__ == "__main__":
    main()
