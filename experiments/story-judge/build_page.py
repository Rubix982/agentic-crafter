#!/usr/bin/env python3
"""E-081: build the local rating page. R' is E-073's preferred version (assembled by E-073's builder); R''' is R' with the
deferred and failure-prevention sections replaced by local/<slug>-story.md. Checks the keep rule (every decision's key
terms present in R''') before writing local/rate.html and local/key.json (gitignored)."""
import html, json, pathlib, random, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]; L = H / "local"
src = (ROOT / "experiments/diagram-judge/build_page.py").read_text()
ns = {"__file__": str(ROOT / "experiments/diagram-judge/build_page.py")}
exec(src[:src.index("key, sections, tabs")], ns)  # E-073's helpers: assemble, md, CRIT, COS
SPANS = {"wonderly": ("## Deferred, and why", "## Order of work"), "webflow": ("**Deferred, with reasons**", "**Code rules**")}
KEEP = json.loads((H / "keep_terms.json").read_text())
QS = [("overall", "1. Overall: " + ns["CRIT"]),
      ("reasons", "2. Follow the reasons: in the sections on what is deferred and on preventing failures, can you follow why each decision is there?"),
      ("effort", "3. Effort: how easy are those sections to read without going back over them?")]

def story(slug):
    rp = ns["assemble"](slug)[1]; a, b = SPANS[slug]
    i, j = rp.index(a), rp.index(b)
    rs = rp[:i] + (L / f"{slug}-story.md").read_text().strip() + "\n\n" + rp[j:]
    flat = re.sub(r"\s+", " ", rs).lower()
    missing = [t for t in KEEP[slug] if re.sub(r"\s+", " ", t).lower() not in flat]
    return rp, rs, missing, len(rp[i:j].split()), len(rs[i:i + len(rs) - len(rp) + (j - i)].split())

def render(slug, arm, text):
    f = L / f"{slug}-{arm}.md"; f.write_text(text)
    out = subprocess.run(["node", str(ROOT / "software-diagrams/render.mjs"), str(f), str(L / "render")], capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stdout + out.stderr
    return [f"render/{slug}-{arm}-{i}.png" for i in range(1, text.count("```mermaid") + 1)]

if __name__ == "__main__":
    key, sections, tabs, report = {}, [], [], {}
    for n, (slug, name) in enumerate(ns["COS"]):
        rp, rs, missing, w_old, w_new = story(slug)
        report[slug] = {"missing_terms": missing, "section_words_Rp": w_old, "section_words_Rs": w_new, "words_Rp": len(rp.split()), "words_Rs": len(rs.split())}
        if missing: continue
        arms = ["Rp", "Rs"]; random.Random(f"E-081-{slug}").shuffle(arms)
        labels = dict(zip("AB", arms)); key[slug] = labels
        texts = {"Rp": rp, "Rs": rs}; imgs = {a: render(slug, a, texts[a]) for a in texts}
        panels = "".join(f'<div class="panel"><div class="ph">{name} · Version {lab} <span>{len(re.sub(r"```mermaid.*?```", "", texts[a], flags=re.S).split())} words</span></div>'
                         f'<div class="doc">{ns["md"](texts[a], imgs[a])}</div></div>' for lab, a in labels.items())
        form = f'<div class="panel rate"><div class="ph">Your rating · {name}</div><div class="doc"><p class="hint">Only two sections differ: what is deferred, and the decisions grouped by the failure each prevents. Score each version from 1 (poor) to 10 (excellent).</p>'
        for q, text in QS:
            form += (f'<div class="q"><p>{html.escape(text)}</p><div class="pair">' + "".join(
                f'<label>{lab} <select name="{slug}-{q}-{lab}"><option value=""></option>' + "".join(f"<option>{k}</option>" for k in range(1, 11)) + "</select></label>" for lab in "AB") + "</div></div>")
        nxt = ns["COS"][n + 1] if n + 1 < len(ns["COS"]) else None
        form += ('<div class="q"><p>4. Which would you hand over?</p><div class="pair">' + "".join(f'<label><input type="radio" name="{slug}-prefer" value="{lab}"> {lab}</label>' for lab in "AB") + "</div></div>"
                 + f'<textarea name="{slug}-notes" rows="5" placeholder="Notes (optional): what made the difference"></textarea>'
                 + (f'<p class="next"><button data-tab="{nxt[0]}">Next: {nxt[1]} →</button></p>' if nxt else '<p class="next"><button id="show2">Done: show results</button></p>') + "</div></div>")
        sections.append(f'<section class="co" id="co-{slug}"{"" if n == 0 else " hidden"}>{panels}{form}</section>')
        tabs.append(f'<button class="tab{" on" if n == 0 else ""}" data-tab="{slug}">{name}</button>')
    print(json.dumps(report, indent=1))
    if any(r["missing_terms"] for r in report.values()): sys.exit("keep rule failed: fix the rewrite or the term list")
    old = (ROOT / "experiments/diagram-judge/local/rate.html").read_text()
    head = old[:old.index("<header>")].replace("Blind rating, round 2", "Blind rating, round 3")
    tail = old[old.index('<div id="res"'):].replace("'e073-ratings'", "'e081-ratings'").replace("experiment:'E-073'", "experiment:'E-081'").replace("['overall','opening','diagrams']", "['overall','reasons','effort']")
    page = (head + f'<header><h1>Blind rating, round 3</h1>{"".join(tabs)}<small>Two versions, A and B in a random order; only two sections differ. Read side by side, then rate on the right.</small><span class="sp"></span><button id="jump">Jump to the changed sections</button> <button id="show">Show results</button></header>\n'
            + "".join(sections) + "\n" + tail)
    jump = """<script>
document.getElementById('jump').onclick=()=>{ document.querySelectorAll('.co:not([hidden]) .panel:not(.rate) .doc').forEach(doc=>{
  const el=[...doc.querySelectorAll('h1,h2,h3,h4,h5,h6,p,strong')].find(e=>e.textContent.trim().startsWith('Deferred'));
  if(el) doc.scrollTop = el.getBoundingClientRect().top - doc.getBoundingClientRect().top + doc.scrollTop - 8; }); };
</script></body>"""
    page = page.replace("</body>", jump, 1)
    (L / "rate.html").write_text(page); (L / "key.json").write_text(json.dumps(key)); print("page written")
