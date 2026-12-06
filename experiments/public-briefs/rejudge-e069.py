# E-069 repair: re-run the two Sonnet judgments of 301234 whose verdicts did not parse, same prompt and labels; keep the raw text.
import json, pathlib, re, subprocess, tempfile, importlib.util, sys
HERE = pathlib.Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("pbj", HERE / "judge.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
P = m.prompt_for("code"); qs = {q["id"]: q for q in json.loads((HERE / "sources" / "selected-code.json").read_text())}
out = HERE / "runs" / "code" / "judge-claude-sonnet-5-5-S"
for rep in (1, 2):
    f = out / f"301234-r{rep}.json"; rec = json.loads(f.read_text()); q = qs[301234]
    text = {L: (HERE / "runs" / "code" / c / f"301234-{c}.md").read_text() for L, c in rec["labels"].items()}
    prompt = P.format(brief=f"{q['title']}\n\n{q['text']}", **text)
    cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", "claude-sonnet-5-5", "--output-format", "json", "--max-budget-usd", "0.3", "--no-session-persistence"]
    with tempfile.TemporaryDirectory(prefix="pbj-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=600)
    log = json.loads(r.stdout); raw = log.get("result", "")
    mm = re.search(r"\{.*\}", raw, re.S)
    try: v = json.loads(mm.group(0)) if mm else None
    except json.JSONDecodeError: v = None
    rec.update({"verdict": v, "raw": raw[:3000], "cost_first": rec["cost"], "cost": log.get("total_cost_usd"), "rerun": "E-069 repair: first verdict unparsed"})
    f.write_text(json.dumps(rec, indent=1)); print(rep, v and v.get("best"), v and v.get("scores"), log.get("total_cost_usd"), (raw[:200] if not v else ""))
