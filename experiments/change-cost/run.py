#!/usr/bin/env python3
"""E-030/E-032 change-cost benchmark: one trajectory = write code from a spec, then change it for each change request.

  run.py --task sync --cond A --sample 1 --dry-run        reference solutions and tests instead of a model (no cost)
  run.py --task sync --cond B --sample 1 --model claude-opus-5-5 --budget 2.00

Conditions: A = plain; B = told to consult the coding-styles brain first (skill workflow appended);
P = placebo: told to list the design decisions and trade-offs before writing, without cards.
All run `claude -p --bare --disable-slash-commands` in a fresh temporary folder outside this repository, so none
sees the user's CLAUDE.md, memory, installed skills, or the held-out tests. `python3` inside a run is a throwaway
virtual environment without pip. --bare bills ANTHROPIC_API_KEY; each step is capped by --budget.

A task folder holds task.json {"module", "tests", "steps"}, spec1.md..specN.md, accept1..N.py (held out),
ref1..N/ (reference module and reference tests) and optional mutants1..N.json (single-bug edits of each reference).
Writes runs/<task>/<cond>-<sample>[-dry]/ : stepK/ snapshots, stepK.json logs, result.json."""
import argparse, ast, difflib, json, os, pathlib, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LOOKUP = ROOT / "coding-styles-brain" / "lookup.py"
SKILL = ROOT / "coding-styles-brain" / "SKILL.md"

BRAIN = ("Before writing code, consult the coding-styles brain, a set of cards on everyday coding decisions: "
         f"run `python3 {LOOKUP} index`, then `python3 {LOOKUP} show <id>` for the cards that bear on this task, "
         "and follow its workflow. End with one line naming the cards that shaped the design. ")
PLACEBO = ("Before writing code, list the main design decisions this task involves and the trade-offs between the "
           "options for each, then choose. End with one line naming the decisions that shaped the design. ")


def prompt(k, module, tests, earlier):
    if k == 1:
        return (f"Implement the specification in SPEC.md in this directory: write {module} and unit tests in {tests} "
                "(unittest, standard library only). Run your tests with `python3 -m unittest` and make them pass. "
                "Do not create other files.")
    return (f"The requirements have changed: read CHANGE{k}.md (earlier documents, still in force except where changed: "
            f"{', '.join(earlier)}). Update {module} and {tests} accordingly, and run the tests until they pass. "
            "Do not create other files.")


def claude(ws, text, cond, model, budget, env):
    pre = {"B": BRAIN, "P": PLACEBO}.get(cond, "")
    cmd = ["claude", "-p", pre + text, "--bare", "--disable-slash-commands", "--model", model,
           "--permission-mode", "acceptEdits",
           "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Bash(python3:*)",
           "--disallowedTools", "Bash(python3 -m pip:*)", "Bash(pip:*)", "Bash(pip3:*)",
           "--output-format", "json", "--max-budget-usd", str(budget), "--no-session-persistence"]
    if cond == "B":
        cmd += ["--append-system-prompt-file", str(SKILL)]
    out = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=2400, env=env)
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {"error": "no json", "stdout": out.stdout[-2000:], "stderr": out.stderr[-2000:]}


def unittest_in(d, module):
    r = subprocess.run([sys.executable, "-m", "unittest", "-v", module], cwd=d, capture_output=True, text=True, timeout=300)
    lines = r.stderr.splitlines()
    ran = next((int(l.split()[1]) for l in lines if l.startswith("Ran ")), 0)
    status = {}
    for l in lines:  # "test_x (mod.Class.test_x) ... ok" -> per-test status
        if " ... " in l and l.split(" ... ")[-1].strip() in ("ok", "FAIL", "ERROR"):
            status[l.split(" ... ")[0].strip()] = l.split(" ... ")[-1].strip()
    if ran == 0 and r.returncode != 0:
        return {"ran": 0, "failed": None, "note": (lines[-1] if lines else "no output")[:200], "status": {}}
    return {"ran": ran, "failed": sum(v != "ok" for v in status.values()), "status": status}


def check(module_src, module_name, test_file, test_module):
    """Run test_file (as test_module) against module_src saved as module_name, in a clean folder."""
    with tempfile.TemporaryDirectory() as d:
        pathlib.Path(d, module_name).write_text(module_src)
        shutil.copy(test_file, pathlib.Path(d) / f"{test_module}.py")
        return unittest_in(d, test_module)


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
    a.add_argument("--task", required=True); a.add_argument("--cond", choices=["A", "B", "P"], required=True)
    a.add_argument("--sample", type=int, default=1); a.add_argument("--dry-run", action="store_true")
    a.add_argument("--model", default="claude-opus-5-5"); a.add_argument("--budget", type=float, default=2.0)
    o = a.parse_args()
    task = HERE / "tasks" / o.task
    cfg = json.loads((task / "task.json").read_text())
    module, tests, n = cfg["module"], cfg["tests"], cfg["steps"]
    tmod = tests[:-3]
    out = HERE / "runs" / o.task / f"{o.cond}-{o.sample}{'-dry' if o.dry_run else ''}"
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix="cc-") as tmp:
        ws = pathlib.Path(tmp) / "work"; ws.mkdir()
        env = dict(os.environ)
        if not o.dry_run:
            venv = pathlib.Path(tmp) / "venv"
            subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(venv)], check=True)
            env["PATH"] = f"{venv / 'bin'}{os.pathsep}{env.get('PATH', '')}"
        names = []
        for k in range(1, n + 1):
            doc = "SPEC.md" if k == 1 else f"CHANGE{k}.md"
            shutil.copy(task / f"spec{k}.md", ws / doc)
            if o.dry_run:
                for f in (module, tests): shutil.copy(task / f"ref{k}" / f, ws / f)
                log = {"dry_run": True}
            else:
                log = claude(ws, prompt(k, module, tests, names), o.cond, o.model, o.budget, env)
            names.append(doc)
            (out / f"step{k}.json").write_text(json.dumps(log, indent=1))
            (out / f"step{k}").mkdir()
            for f in (module, tests):
                if (ws / f).exists(): shutil.copy(ws / f, out / f"step{k}" / f)
    r = {"task": o.task, "cond": o.cond, "sample": o.sample, "dry_run": o.dry_run, "model": None if o.dry_run else o.model, "steps": []}
    prev_src = None
    for k in range(1, n + 1):
        d = out / f"step{k}"; src_f, tst_f = d / module, d / tests
        st = {"step": k, "cost_usd": json.loads((out / f"step{k}.json").read_text()).get("total_cost_usd"),
              "turns": json.loads((out / f"step{k}.json").read_text()).get("num_turns")}
        if not src_f.exists():
            st["missing"] = module; r["steps"].append(st); prev_src = None; continue
        src = src_f.read_text()
        st["accept"] = {f"accept{j}": check(src, module, task / f"accept{j}.py", f"accept{j}") for j in range(1, k + 1)}
        if tst_f.exists():
            st["own_tests"] = check(src, module, tst_f, tmod)
            ref_src = (task / f"ref{k}" / module).read_text()
            on_ref = check(ref_src, module, tst_f, tmod)
            st["own_tests_on_reference"] = on_ref  # failures here = tests coupled to internals, or wrong
            passing = {t for t, v in on_ref["status"].items() if v == "ok"}
            mf = task / f"mutants{k}.json"
            if mf.exists() and passing:  # a bug counts as caught only if a test that passes on the reference fails on it
                caught = {}
                for m in json.loads(mf.read_text()):
                    res = check(ref_src.replace(m["old"], m["new"]), module, tst_f, tmod)
                    caught[m["name"]] = res["failed"] is None or any(res["status"].get(t) != "ok" for t in passing)
                st["seeded_bugs_caught"] = f"{sum(caught.values())}/{len(caught)}"
                st["seeded_bugs_missed"] = sorted(k2 for k2, v in caught.items() if not v)
            elif mf.exists():
                st["seeded_bugs_caught"] = "n/a: no test passes on the reference"
        prev_tests = out / f"step{k-1}" / tests
        if k > 1 and prev_tests.exists():
            st["old_tests_on_new_code"] = check(src, module, prev_tests, tmod)
        if prev_src is not None:
            diff = [l for l in difflib.unified_diff(prev_src.splitlines(), src.splitlines(), lineterm="", n=0)
                    if l[:1] in "+-" and l[:3] not in ("+++", "---")]
            f1, f2 = functions(prev_src), functions(src)
            st.update({"change_lines_added": sum(l.startswith("+") for l in diff),
                       "change_lines_removed": sum(l.startswith("-") for l in diff),
                       "functions_modified": sorted(x for x in f1 if x in f2 and f1[x] != f2[x]),
                       "functions_added": sorted(x for x in f2 if x not in f1),
                       "functions_removed": sorted(x for x in f1 if x not in f2)})
        st["sloc"] = sloc(src)
        prev_src = src
        r["steps"].append(st)
    for st in r["steps"]:
        for key in ("own_tests", "own_tests_on_reference", "old_tests_on_new_code"):
            if isinstance(st.get(key), dict): st[key].pop("status", None)
        for v in st.get("accept", {}).values(): v.pop("status", None)
    (out / "result.json").write_text(json.dumps(r, indent=1))
    print(json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
