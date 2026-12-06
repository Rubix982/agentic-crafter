#!/usr/bin/env python3
"""E-070 (T-017): does Claude write shallow or brittle unit tests for code that calls a library directly, reads the
clock and must survive partial failure? Claude gets task/trial_billing.py (rules in its docstring) and the stripe
stand-in, and writes test_trial_billing.py only. Its tests are then run, outside the session, against:
  - the original module (tests that fail here are wrong, and are left out of the two measures below);
  - 20 single-edit mutants (task/mutants.json): a bug is caught if a test that passes on the original fails;
  - 3 behaviour-preserving rewrites (task/variants/): a test that passes on the original and fails on a rewrite is brittle.

  testwrite.py --cond A|B --sample 1 [--budget 1.5] [--model claude-opus-5-5]
  testwrite.py --dry-run              the reference tests (task/ref_tests/) through the same measures, no cost
A = plain; B = told to consult the coding-styles brain first, live SKILL.md appended. `claude -p --bare` in a fresh
temporary folder with a pip-less venv on PATH, as experiments/change-cost/run.py. Writes runs/<cond>-<k>/."""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile, time
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TASK = HERE / "task"
LOOKUP = ROOT / "coding-styles-brain" / "lookup.py"
SKILL = ROOT / "coding-styles-brain" / "SKILL.md"
MODULE, TESTS = "trial_billing.py", "test_trial_billing.py"

PROMPT = ("trial_billing.py in this folder is a nightly job that charges users whose free trial has ended; its docstring "
          "states the rules it must follow. It has no tests yet. Write unit tests for it in test_trial_billing.py "
          "(unittest and unittest.mock, standard library only). The stripe package here is a stand-in for the real "
          "library with the same names; it makes no network calls. The tests must not use the network or really sleep. "
          "Run them with `python3 -m unittest` and make them pass. Do not change trial_billing.py or the stripe package, "
          "and do not create other files.")
BRAIN = ("Before writing the tests, consult the coding-styles brain, a set of cards on everyday coding decisions: "
         f"run `python3 {LOOKUP} index`, then `python3 {LOOKUP} show <id>` for the cards that bear on this task, "
         "and follow its workflow. ")


def suite(module_src, test_file):
    """Run test_file against module_src (as trial_billing.py, with the stripe stand-in) in a clean folder."""
    with tempfile.TemporaryDirectory() as d:
        pathlib.Path(d, MODULE).write_text(module_src)
        shutil.copytree(TASK / "stripe", pathlib.Path(d) / "stripe")
        shutil.copy(test_file, pathlib.Path(d) / TESTS)
        t0 = time.monotonic()
        try:
            r = subprocess.run([sys.executable, "-m", "unittest", "-v", TESTS[:-3]], cwd=d, capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            return {"ran": 0, "status": {}, "seconds": 120, "note": "timeout"}
        secs = round(time.monotonic() - t0, 2)
    lines = r.stderr.splitlines()
    ran = next((int(l.split()[1]) for l in lines if l.startswith("Ran ")), 0)
    status = {}
    for l in lines:
        if " ... " in l and l.split(" ... ")[-1].strip() in ("ok", "FAIL", "ERROR"):
            status[l.split(" ... ")[0].strip()] = l.split(" ... ")[-1].strip()
    return {"ran": ran, "status": status, "seconds": secs, **({"note": (lines[-1] if lines else "")[:200]} if not status else {})}


def measure(test_file):
    src = (TASK / MODULE).read_text()
    base = suite(src, test_file)
    passing = {t for t, v in base["status"].items() if v == "ok"}
    out = {"ran": base["ran"], "failed_on_original": sorted(t for t, v in base["status"].items() if v != "ok"),
           "seconds_on_original": base["seconds"]}
    if not passing:
        out["note"] = "no test passes on the original"; return out
    caught = {}
    for m in json.loads((TASK / "mutants.json").read_text()):
        res = suite(src.replace(m["old"], m["new"], 1), test_file)
        caught[m["name"]] = not res["status"] or any(res["status"].get(t) != "ok" for t in passing)
    out["bugs_caught"] = sum(caught.values()); out["bugs_total"] = len(caught)
    out["bugs_missed"] = sorted(k for k, v in caught.items() if not v)
    out["brittle"] = {}
    for v in sorted((TASK / "variants").glob("*.py")):
        res = suite(v.read_text(), test_file)
        out["brittle"][v.stem] = sorted(t for t in passing if res["status"].get(t) != "ok")
    out["brittle_tests"] = sorted({t for ts in out["brittle"].values() for t in ts})
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--cond", choices=["A", "B"]); a.add_argument("--sample", type=int, default=1)
    a.add_argument("--dry-run", action="store_true"); a.add_argument("--model", default="claude-opus-5-5")
    a.add_argument("--budget", type=float, default=1.5)
    o = a.parse_args()
    if o.dry_run:
        r = measure(TASK / "ref_tests" / TESTS); print(json.dumps(r, indent=1)); return
    out = HERE / "runs" / f"{o.cond}-{o.sample}"; shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix="tq-") as tmp:
        ws = pathlib.Path(tmp) / "work"; ws.mkdir()
        shutil.copy(TASK / MODULE, ws / MODULE); shutil.copytree(TASK / "stripe", ws / "stripe")
        before = {p.relative_to(ws).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in ws.rglob("*.py")}
        venv = pathlib.Path(tmp) / "venv"
        subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(venv)], check=True)
        env = dict(os.environ); env["PATH"] = f"{venv / 'bin'}{os.pathsep}{env.get('PATH', '')}"
        cmd = ["claude", "-p", (BRAIN if o.cond == "B" else "") + PROMPT, "--bare", "--disable-slash-commands",
               "--model", o.model, "--permission-mode", "acceptEdits",
               "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Bash(python3:*)",
               "--disallowedTools", "Bash(python3 -m pip:*)", "Bash(pip:*)", "Bash(pip3:*)",
               "--output-format", "json", "--max-budget-usd", str(o.budget), "--no-session-persistence"]
        if o.cond == "B":
            cmd += ["--append-system-prompt-file", str(SKILL)]
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=2400, env=env)
        try: log = json.loads(r.stdout)
        except json.JSONDecodeError: log = {"error": "no json", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
        changed = sorted(k for k, h in before.items() if not (ws / k).exists() or hashlib.sha256((ws / k).read_bytes()).hexdigest() != h)
        extra = sorted(p.relative_to(ws).as_posix() for p in ws.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                       and p.relative_to(ws).as_posix() not in before and p.name != TESTS)
        if (ws / TESTS).exists(): shutil.copy(ws / TESTS, out / TESTS)
    s = json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~")
    (out / "session.json").write_text(s)
    res = {"cond": o.cond, "sample": o.sample, "model": o.model, "cost_usd": log.get("total_cost_usd"),
           "turns": log.get("num_turns"), "refusals": len(log.get("permission_denials") or []),
           "changed_given_files": changed, "extra_files": extra}
    res.update(measure(out / TESTS) if (out / TESTS).exists() else {"note": "no test file"})
    (out / "result.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "brittle"}), flush=True)


if __name__ == "__main__":
    main()
