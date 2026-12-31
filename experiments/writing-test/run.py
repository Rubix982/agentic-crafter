#!/usr/bin/env python3
"""E-087 (T-050): explanations written plainly (A) and with the writing brain (B), judged blind by the user; see design.md.
  run.py topics     apply the fixed rule to the saved Stack Exchange results and write topics.json
  run.py answers    pilot (first topic, B), then the other calls one at a time, stopping before a call once the total passes $5
  run.py blind      seeded X/Y labels per topic; writes reading.html (side by side, click a sentence to mark a reread) and blind-key.json
  run.py score      read results.json (copied from reading.html) and apply the frozen decision rule"""
import html, importlib.util, json, pathlib, random, re, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
BRAIN = ROOT / "writing-brain"; LOOKUP, CHECK = BRAIN / "lookup.py", BRAIN / "check.py"
SE = ROOT / "agents/researcher/findings/web-sources/writing/raw/se"; RUNS = HERE / "runs"
SITES = {"math": ("Mathematics Stack Exchange", "https://math.stackexchange.com"), "stats": ("Cross Validated", "https://stats.stackexchange.com")}
ASK = ("A reader asked on {site}: \"{title}\"\n\nExplain this to a reader who is comfortable with school algebra but has not studied "
       "the subject. Write about 300 words of plain prose: no headings, no bullet lists, and no sources or notes line. "
       "Reply with the explanation only.")
PRE_B = (f"Before writing, consult the writing brain: run `python3 {LOOKUP} index`, then `python3 {LOOKUP} show <id> <id> ...` for the "
         f"cards that bear on explaining this idea (start with the explain.* cards), and follow its workflow. Check your draft with "
         f"one command, `python3 {CHECK} - <<'EOF'` followed by the draft and a line `EOF` (only python3 commands are allowed), "
         f"and judge each flag against its card before your final reply.\n\n")

def topics():
    skip_tags = {"big-list", "reference-request", "book-recommendation"}
    out = []
    for site in SITES:
        items = json.loads((SE / f"{site}.json").read_text())["items"]
        taken = 0
        for q in sorted(items, key=lambda q: -q["score"]):
            title = html.unescape(q["title"]).strip()
            if skip_tags & set(q["tags"]) or re.search(r"\b(books?|references?|list)\b", title, re.I): continue
            out.append({"id": f"{site}{taken + 1}", "site": SITES[site][0], "title": title, "score": q["score"], "link": q["link"]})
            taken += 1
            if taken == 4: break
    (HERE / "topics.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    for t in out: print(t["id"], t["score"], t["title"])

def spent():
    return sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for f in RUNS.glob("*.json"))

def call(t, arm, cap):
    f = RUNS / f"{t['id']}-{arm}.json"
    if f.exists(): return json.loads(f.read_text())
    if spent() > 5.0: sys.exit(f"stop: total ${spent():.2f} passed $5")
    prompt = ASK.format(site=t["site"], title=t["title"])
    if arm == "A":
        cmd = ["claude", "-p", prompt, "--tools", ""]
    else:
        cmd = ["claude", "-p", PRE_B + prompt, "--allowedTools", "Bash(python3:*)", "Read",
               "--add-dir", str(BRAIN), "--append-system-prompt-file", str(BRAIN / "SKILL.md")]
    cmd += ["--bare", "--disable-slash-commands", "--model", "claude-opus-5-5", "--output-format", "json",
            "--max-budget-usd", f"{cap:.2f}", "--no-session-persistence"]
    with tempfile.TemporaryDirectory(prefix="e087-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=1500)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stderr": r.stderr[-1500:]}
    log.pop("prompt", None)
    f.write_text(json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~"))
    (RUNS / f"{t['id']}-{arm}.md").write_text(log.get("result", ""))
    print(t["id"], arm, log.get("total_cost_usd"), log.get("num_turns"), log.get("subtype"),
          len(log.get("permission_denials") or []), f"total ${spent():.2f}", flush=True)
    return log

def answers():
    RUNS.mkdir(exist_ok=True); T = json.loads((HERE / "topics.json").read_text())
    pilot = call(T[0], "B", 1.50)
    capB = max(1.00, 2 * (pilot.get("total_cost_usd") or 0.5))
    print("cap B", round(capB, 2), flush=True)
    for t in T:
        call(t, "A", 0.40)
        if t is not T[0]: call(t, "B", capB)

def clean(text):
    """Strip a trailing sources or notes line from either arm, the same way, so it cannot give the arm away."""
    lines = text.strip().split("\n")
    while lines and re.match(r"\s*(\*\*|_)?(sources?|notes?|references?)\b", lines[-1], re.I): lines.pop()
    return "\n".join(lines).strip()

def sentences(text):
    spec = importlib.util.spec_from_file_location("c", CHECK); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
    return c.sentences(text)

def blind():
    T = json.loads((HERE / "topics.json").read_text()); key, blocks = {}, []
    for t in T:
        arms = {a: clean((RUNS / f"{t['id']}-{a}.md").read_text()) for a in "AB" if (RUNS / f"{t['id']}-{a}.md").exists()}
        if len(arms) < 2: continue
        labels = ["X", "Y"]; random.Random(f"E-087-{t['id']}").shuffle(labels)
        side = {}
        for a, L in zip("AB", labels): key[f"{t['id']}-{L}"] = a; side[L] = arms[a]
        cols = []
        for L in "XY":
            spans = "".join(f'<span class="s" data-t="{t["id"]}" data-l="{L}" data-i="{i}">{html.escape(s)} </span>' for i, s in enumerate(sentences(side[L])))
            cols.append(f'<div class="col"><h3>{L}</h3><p>{spans}</p></div>')
        pick = "".join(f'<label><input type="radio" name="{t["id"]}" value="{v}"> {v}</label> ' for v in ("X", "Y", "equal"))
        blocks.append(f'<section><h2>{html.escape(t["title"])}</h2><p class="src">Asked on {html.escape(t["site"])} '
                      f'(<a href="{t["link"]}">question</a>, {t["score"]} votes)</p><div class="pair">{"".join(cols)}</div>'
                      f'<p class="pick">Which would you rather learn from? {pick}</p></section>')
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>E-087 reading sheet</title><style>
body{{font:17px/1.6 Georgia,serif;max-width:1200px;margin:2rem auto;padding:0 1rem;color:#222}}
.pair{{display:flex;gap:2rem}} .col{{flex:1}} .s{{cursor:pointer}} .s.re{{background:#ffe08a}}
section{{border-top:1px solid #ccc;padding-top:1rem;margin-top:2rem}} .src{{color:#666;font-size:14px}} button{{font-size:16px}}
</style></head><body><h1>Which explanation would you rather learn from?</h1>
<p>Eight ideas, two explanations each, labelled X and Y in an order that changes from pair to pair. Read both. Click any sentence
you had to read twice (click again to unmark), then choose X, Y or equal. At the end, press the button and paste what it copies into the chat.</p>
{''.join(blocks)}
<p><button id="done">Copy my answers</button> <span id="ok"></span></p>
<script>
document.querySelectorAll('.s').forEach(s => s.onclick = () => s.classList.toggle('re'));
document.getElementById('done').onclick = () => {{
  const out = {{}};
  document.querySelectorAll('section').forEach(sec => {{
    const id = sec.querySelector('input').name, c = sec.querySelector('input:checked');
    const re = [...sec.querySelectorAll('.s.re')].map(s => s.dataset.l + s.dataset.i);
    out[id] = {{pick: c ? c.value : null, reread: re}};
  }});
  const t = JSON.stringify(out); navigator.clipboard.writeText(t).then(() => document.getElementById('ok').textContent = 'Copied.',
    () => {{ document.getElementById('ok').textContent = t; }});
}};
</script></body></html>"""
    (HERE / "reading.html").write_text(page); (HERE / "blind-key.json").write_text(json.dumps(key, indent=1))
    print(len(blocks), "pairs in reading.html")

def score():
    key = json.loads((HERE / "blind-key.json").read_text()); res = json.loads((HERE / "results.json").read_text())
    wins = {"A": 0, "B": 0, "equal": 0}; rereads = {"A": 0, "B": 0}
    for tid, r in res.items():
        if r["pick"] in ("X", "Y"): wins[key[f"{tid}-{r['pick']}"]] += 1
        elif r["pick"] == "equal": wins["equal"] += 1
        for m in r["reread"]: rereads[key[f"{tid}-{m[0]}"]] += 1
    b = wins["B"]
    verdict = "helps" if b >= 7 else "hurts" if b <= 1 else "no clear difference at this size"
    out = f"brain preferred {b} of {len(res)}, plain {wins['A']}, equal {wins['equal']}; rereads: plain {rereads['A']}, brain {rereads['B']}; verdict: {verdict}"
    (HERE / "result.txt").write_text(out + "\n"); print(out)

if __name__ == "__main__":
    {"topics": topics, "answers": answers, "blind": blind, "score": score}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
