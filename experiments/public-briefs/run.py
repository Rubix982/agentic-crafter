#!/usr/bin/env python3
"""E-051 (T-027): answer public questions under A (plain), P (placebo) and C (the brain's live SKILL.md).
Prompts and word caps are imported from each brain's earlier experiment, so they are the same word for word:
company from experiments/company-test/run.py (E-035), system from experiments/sd-judge/run.py (E-047),
code from experiments/code-judge/run.py (E-050). C uses that experiment's brain prompt with the live SKILL.md.
S (E-069, code only) = C with skill-s.md: the coding SKILL.md as E-051 ran it (28afb6f) plus a step 7 on showing code that was run.

  run.py --domain company|system|code --cond A|P|C [--budget 1.0] [--dry-run]
Questions: sources/selected-<domain>.json (gitignored). Answers: runs/<domain>/<cond>/<id>-<cond>.md and .json."""
import argparse, importlib.util, json, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = {"company": ("company-test", "company-brain"), "system": ("sd-judge", "system-design-brain"), "code": ("code-judge", "coding-styles-brain")}

def earlier(domain, name):
    spec = importlib.util.spec_from_file_location(f"{domain}_{name}", ROOT / "experiments" / EXP[domain][0] / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def question(q):
    return f"{q['title']}\n\n{q['text']}"

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--domain", choices=list(EXP), required=True); a.add_argument("--cond", choices=["A", "P", "C", "S"], required=True)
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--budget", type=float, default=1.0); a.add_argument("--dry-run", action="store_true")
    o = a.parse_args()
    m = earlier(o.domain, "run"); brain = ROOT / EXP[o.domain][1]
    pre = {"A": m.PRE["A"], "P": m.PRE["P"], "C": m.PRE["B"], "S": m.PRE["B"]}[o.cond]
    assert o.cond != "S" or o.domain == "code"
    qs = json.loads((HERE / "sources" / f"selected-{o.domain}.json").read_text())
    out = HERE / "runs" / o.domain / f"{o.cond}{'-dry' if o.dry_run else ''}"; out.mkdir(parents=True, exist_ok=True)
    for q in qs:
        prompt = pre + question(q) + m.TAIL
        if o.dry_run:
            log = {"dry_run": True, "prompt": prompt, "result": f"(stub for {q['id']} under {o.cond})"}
        else:
            cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", o.model,
                   "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
            if o.cond in ("C", "S"):
                cmd += ["--allowedTools", "Bash(python3:*)", "Bash(cd:*)", "Read", "--add-dir", str(brain),
                        "--append-system-prompt-file", str(brain / "SKILL.md") if o.cond == "C" else str(HERE / "skill-s.md")]
            with tempfile.TemporaryDirectory(prefix="pb-") as ws:
                r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
            try: log = json.loads(r.stdout)
            except json.JSONDecodeError: log = {"error": "no json", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
        log.pop("prompt", None) if not o.dry_run else None
        s = json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~")
        (out / f"{q['id']}-{o.cond}.json").write_text(s)
        (out / f"{q['id']}-{o.cond}.md").write_text(log.get("result", ""))
        print(o.domain, q["id"], o.cond, log.get("total_cost_usd"), log.get("num_turns"), len(log.get("permission_denials") or []), flush=True)

if __name__ == "__main__":
    main()
