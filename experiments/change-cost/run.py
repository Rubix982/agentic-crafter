#!/usr/bin/env python3
"""E-030 change-cost benchmark: one trajectory = write the code from spec 1, then change it for spec 2.

  run.py --task pricing --cond A --sample 1 --dry-run       reference solutions instead of a model (no cost)
  run.py --task pricing --cond B --sample 1 --model claude-opus-5-5 --budget 2.00

Conditions: A = Claude Code with no brain; B = the same, told to consult the coding-styles brain first.
Both run `claude -p --bare --disable-slash-commands` in a fresh temporary folder outside this repository,
so neither sees the user's CLAUDE.md, memory, installed skills, or the held-out acceptance tests.
--bare authenticates with ANTHROPIC_API_KEY only: real runs are billed; each step is capped by --budget.
Writes runs/<task>/<cond>-<sample>/ : step1/, step2/ (code snapshots), step1.json, step2.json, result.json."""
import argparse, ast, difflib, json, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOOKUP = ROOT / "coding-styles-brain" / "lookup.py"
SKILL = ROOT / "coding-styles-brain" / "SKILL.md"
FILES = ("pricing.py", "test_pricing.py")

P1 = ("Implement the specification in SPEC.md in this directory: write pricing.py and unit tests in "
      "test_pricing.py (unittest, standard library only). Run your tests with `python3 -m unittest` "
      "and make them pass. Do not create other files.")
P2 = ("The requirements have changed: read CHANGE.md (SPEC.md still describes the original rules). "
      "Update pricing.py and test_pricing.py accordingly, and run the tests until they pass. "
      "Do not create other files.")
BRAIN = ("Before writing code, consult the coding-styles brain, a set of cards on everyday coding decisions: "
         f"run `python3 {LOOKUP} index`, then `python3 {LOOKUP} show <id>` for the cards that bear on this task, "
         "and follow its workflow. End with one line naming the cards that shaped the design. ")


def claude(ws, prompt, cond, model, budget):
    cmd = ["claude", "-p", (BRAIN if cond == "B" else "") + prompt, "--bare", "--disable-slash-commands",
           "--model", model, "--permission-mode", "acceptEdits",
           "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Bash(python3:*)",
           "--output-format", "json", "--max-budget-usd", str(budget), "--no-session-persistence"]
    if cond == "B":
        cmd += ["--append-system-prompt-file", str(SKILL)]
    out = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1800)
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {"error": "no json", "stdout": out.stdout[-2000:], "stderr": out.stderr[-2000:]}


def unittest_in(dirpath, module):
    r = subprocess.run([sys.executable, "-m", "unittest", "-v", module], cwd=dirpath, capture_output=True, text=True, timeout=300)
    lines = r.stderr.splitlines()
    ran = next((int(l.split()[1]) for l in lines if l.startswith("Ran ")), 0)
    bad = sum(1 for l in lines if l.endswith("... FAIL") or l.endswith("... ERROR"))
    if ran == 0 and r.returncode != 0:  # import error and the like
        return {"ran": 0, "failed": None, "note": lines[-1] if lines else "no output"}
    return {"ran": ran, "failed": bad}


def check(code_dir, test_file, module):
    with tempfile.TemporaryDirectory() as d:
        shutil.copy(code_dir / "pricing.py", d)
        shutil.copy(test_file, pathlib.Path(d) / f"{module}.py")
        return unittest_in(d, module)


def functions(src):
    out = {}
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return out
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.setdefault(node.name, ast.get_source_segment(src, node))
    return out


def sloc(src):
    return sum(1 for l in src.splitlines() if l.strip() and not l.strip().startswith("#"))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--task", default="pricing"); a.add_argument("--cond", choices=["A", "B"], required=True)
    a.add_argument("--sample", type=int, default=1); a.add_argument("--dry-run", action="store_true")
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--budget", type=float, default=2.0)
    o = a.parse_args()
    task = HERE / "tasks" / o.task
    out = HERE / "runs" / o.task / f"{o.cond}-{o.sample}{'-dry' if o.dry_run else ''}"
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix="cc-") as tmp:
        ws = pathlib.Path(tmp)
        for step, spec, prompt, ref in ((1, "spec1.md", P1, "ref1"), (2, "spec2.md", P2, "ref2")):
            shutil.copy(task / spec, ws / ("SPEC.md" if step == 1 else "CHANGE.md"))
            if o.dry_run:  # stand-in for the model: reference code and tests
                for f in FILES: shutil.copy(task / ref / f, ws / f)
                log = {"dry_run": True}
            else:
                log = claude(ws, prompt, o.cond, o.model, o.budget)
            (out / f"step{step}.json").write_text(json.dumps(log, indent=1))
            (out / f"step{step}").mkdir()
            for f in FILES:
                if (ws / f).exists(): shutil.copy(ws / f, out / f"step{step}" / f)
    s1, s2 = out / "step1", out / "step2"
    have = all((d / "pricing.py").exists() for d in (s1, s2))
    r = {"task": o.task, "cond": o.cond, "sample": o.sample, "dry_run": o.dry_run, "model": None if o.dry_run else o.model}
    if have:
        a1, a2 = (s1 / "pricing.py").read_text(), (s2 / "pricing.py").read_text()
        diff = [l for l in difflib.unified_diff(a1.splitlines(), a2.splitlines(), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
        f1, f2 = functions(a1), functions(a2)
        r.update({
            "accept1_on_step1": check(s1, task / "accept1.py", "accept1"),
            "accept2_on_step2": check(s2, task / "accept2.py", "accept2"),
            "accept1_on_step2": check(s2, task / "accept1.py", "accept1"),
            "own_tests_step1": check(s1, s1 / "test_pricing.py", "test_pricing") if (s1 / "test_pricing.py").exists() else None,
            "own_tests_step2": check(s2, s2 / "test_pricing.py", "test_pricing") if (s2 / "test_pricing.py").exists() else None,
            "old_tests_on_new_code": check(s2, s1 / "test_pricing.py", "test_pricing") if (s1 / "test_pricing.py").exists() else None,
            "change_lines_added": sum(1 for l in diff if l.startswith("+")),
            "change_lines_removed": sum(1 for l in diff if l.startswith("-")),
            "functions_modified": sorted(n for n in f1 if n in f2 and f1[n] != f2[n]),
            "functions_added": sorted(n for n in f2 if n not in f1),
            "functions_removed": sorted(n for n in f1 if n not in f2),
            "sloc_step1": sloc(a1), "sloc_step2": sloc(a2),
        })
    for k in ("step1", "step2"):
        j = json.loads((out / f"{k}.json").read_text())
        r[f"{k}_cost_usd"] = j.get("total_cost_usd"); r[f"{k}_turns"] = j.get("num_turns")
    (out / "result.json").write_text(json.dumps(r, indent=1))
    print(json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
