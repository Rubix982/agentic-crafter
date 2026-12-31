#!/usr/bin/env python3
"""Blind pair tests judged by the user: the shared parts (E-088 onward; E-087 used the same pattern in its own run.py).

A test's run.py gives its topics, its two arms (each a function from topic to `claude -p` arguments) and its budget, then
calls `answers`, `blind` and `score` from here. The reading page shows each pair side by side as X and Y in a seeded order,
lets the reader click sentences they had to reread, and copies the answers as JSON to paste back."""
import html, importlib.util, json, pathlib, random, re, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
CHECK = ROOT / "writing-brain" / "check.py"

def _sentences():
    spec = importlib.util.spec_from_file_location("c", CHECK); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
    return c.sentences

def spent(runs):
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in runs.glob("*.json"))

def call(runs, tid, arm, args, cap, budget, model="claude-opus-5-5"):
    """One `claude -p` call, saved as runs/<tid>-<arm>.json and .md; skipped if done; refused once the total passes budget."""
    f = runs / f"{tid}-{arm}.json"
    if f.exists(): return json.loads(f.read_text())
    if spent(runs) > budget: sys.exit(f"stop: total ${spent(runs):.2f} passed ${budget:.2f}")
    cmd = ["claude", "-p", *args, "--bare", "--disable-slash-commands", "--model", model, "--output-format", "json",
           "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence"]
    with tempfile.TemporaryDirectory(prefix="blindpair-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
    log.pop("prompt", None)
    f.write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
    (runs / f"{tid}-{arm}.md").write_text(log.get("result", ""))
    print(tid, arm, log.get("total_cost_usd"), log.get("num_turns"), log.get("subtype"),
          len(log.get("permission_denials") or []), f"total ${spent(runs):.2f}", flush=True)
    return log

def clean(text):
    """Strip a trailing sources or notes line, the same way in every arm, so it cannot give the arm away."""
    lines = text.strip().split("\n")
    while lines and re.match(r"\s*(\*\*|_)?(sources?|notes?|references?)\b", lines[-1], re.I): lines.pop()
    return "\n".join(lines).strip()

def density(text):
    """Symbols and single-letter variables, and numbers, per 100 words (the E-087 after-the-fact count, now a component)."""
    words = len(re.findall(r"[A-Za-z][A-Za-z'’-]*", text)) or 1
    sym = len(re.findall(r"[=×÷−+<>∑∫√^]|(?<![A-Za-z])[a-zA-Z](?![A-Za-z'’])", text)) - len(re.findall(r"(?<![A-Za-z])[aAI](?![A-Za-z'’])", text))
    nums = len(re.findall(r"\d+(?:\.\d+)?", text))
    return {"words": words, "symbols per 100 words": round(100 * sym / words, 1), "numbers per 100 words": round(100 * nums / words, 1)}

def blind(here, topics, arms, seed):
    """Write reading.html and blind-key.json for the topics whose two arms both have answers."""
    runs, sentences, key, blocks = here / "runs", _sentences(), {}, []
    for t in topics:
        texts = {a: clean((runs / f"{t['id']}-{a}.md").read_text()) for a in arms if (runs / f"{t['id']}-{a}.md").exists()}
        if len(texts) < 2: continue
        labels = ["X", "Y"]; random.Random(f"{seed}-{t['id']}").shuffle(labels)
        side = {}
        for a, L in zip(arms, labels): key[f"{t['id']}-{L}"] = a; side[L] = texts[a]
        cols = [f'<div class="col"><h3>{L}</h3><p>' + "".join(
            f'<span class="s" data-l="{L}" data-i="{i}">{html.escape(s)} </span>' for i, s in enumerate(sentences(side[L]))) + "</p></div>" for L in "XY"]
        pick = "".join(f'<label><input type="radio" name="{t["id"]}" value="{v}"> {v}</label> ' for v in ("X", "Y", "equal"))
        blocks.append(f'<section><h2>{html.escape(t["title"])}</h2><p class="src">Asked on {html.escape(t["site"])} '
                      f'(<a href="{t["link"]}">question</a>, {t["score"]} votes)</p><div class="pair">{"".join(cols)}</div>'
                      f'<p class="pick">Which would you rather learn from? {pick}</p></section>')
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{seed} reading sheet</title><style>
body{{font:17px/1.6 Georgia,serif;max-width:1200px;margin:2rem auto;padding:0 1rem;color:#222}}
.pair{{display:flex;gap:2rem}} .col{{flex:1}} .s{{cursor:pointer}} .s.re{{background:#ffe08a}}
section{{border-top:1px solid #ccc;padding-top:1rem;margin-top:2rem}} .src{{color:#666;font-size:14px}} button{{font-size:16px}}
</style></head><body><h1>Which explanation would you rather learn from?</h1>
<p>{len(blocks)} ideas, two explanations each, labelled X and Y in an order that changes from pair to pair. Read both. Click any sentence
you had to read twice (click again to unmark), then choose X, Y or equal. At the end, press the button and paste what it copies into the chat.</p>
{''.join(blocks)}
<p><button id="done">Copy my answers</button> <span id="ok"></span></p>
<script>
document.querySelectorAll('.s').forEach(s => s.onclick = () => s.classList.toggle('re'));
document.getElementById('done').onclick = () => {{
  const out = {{}};
  document.querySelectorAll('section').forEach(sec => {{
    const id = sec.querySelector('input').name, c = sec.querySelector('input:checked');
    out[id] = {{pick: c ? c.value : null, reread: [...sec.querySelectorAll('.s.re')].map(s => s.dataset.l + s.dataset.i)}};
  }});
  const t = JSON.stringify(out); navigator.clipboard.writeText(t).then(() => document.getElementById('ok').textContent = 'Copied.',
    () => {{ document.getElementById('ok').textContent = t; }});
}};
</script></body></html>"""
    (here / "reading.html").write_text(page); (here / "blind-key.json").write_text(json.dumps(key, indent=1))
    print(len(blocks), "pairs in reading.html")

def score(here, arms):
    """Unblind results.json: wins per arm, ties, and rereads per arm."""
    key = json.loads((here / "blind-key.json").read_text()); res = json.loads((here / "results.json").read_text())
    wins = {a: 0 for a in arms} | {"equal": 0}; rereads = {a: 0 for a in arms}
    for tid, r in res.items():
        if r["pick"] in ("X", "Y"): wins[key[f"{tid}-{r['pick']}"]] += 1
        elif r["pick"] == "equal": wins["equal"] += 1
        for m in r["reread"]: rereads[key[f"{tid}-{m[0]}"]] += 1
    return wins, rereads, len(res)
