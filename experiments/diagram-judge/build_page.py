#!/usr/bin/env python3
"""E-073: build the local blind rating page (design.md). For each company, assembles R (as rated in E-067) and R' (R with
the opening and diagram set from local/<slug>-opening.md and local/<slug>-diagrams.md, nothing else changed), renders
every diagram of both with software-diagrams/render.mjs, and writes local/rate.html and local/key.json (gitignored)."""
import html, json, pathlib, random, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]; L = H / "local"
sys.path.insert(0, str(ROOT / "experiments/reverse-arch"))
from rt_test import final  # the R text exactly as E-067 showed it
COS = [("wonderly", "Wonderly"), ("webflow", "Webflow")]
CRIT = ("Which design is more useful to hand a founding team of two to four engineers who start building next month? Consider whether "
        "what gets built first addresses what is most uncertain or most costly to get wrong; whether it keeps the decisions that prevent "
        "serious failures (money, security, legal); whether it is concrete enough to start from; and whether it leaves out what is not needed yet.")
QS = [("overall", "1. Overall: " + CRIT),
      ("opening", "2. Easy to follow from the start: does it say what the product is and for whom before the detail, in plain words, at a pace you can follow?"),
      ("diagrams", "3. Diagrams: can you tell from the diagrams alone what the system is, who uses it and how the main path works?")]

def assemble(slug):
    r = final(slug, "R")[0]
    opening = (L / f"{slug}-opening.md").read_text().strip()
    diagrams = (L / f"{slug}-diagrams.md").read_text().strip()
    blocks = re.findall(r"```mermaid\n.*?```", r, re.S); assert len(blocks) == 1, slug
    rp = r.replace(blocks[0], diagrams)
    first = rp.splitlines()[0]
    rp = (first + "\n\n" + opening + "\n\n" + "\n".join(rp.splitlines()[1:])) if first.startswith("# ") else (opening + "\n\n" + rp)
    return r, rp

def render(slug, arm, text):
    f = L / f"{slug}-{arm}.md"; f.write_text(text)
    out = subprocess.run(["node", str(ROOT / "software-diagrams/render.mjs"), str(f), str(L / "render")], capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stdout + out.stderr
    return [f"render/{slug}-{arm}-{i}.png" for i in range(1, text.count("```mermaid") + 1)]

def inline(t):
    t = html.escape(t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", t)
def md(text, images=None):
    images = list(images or [])
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        l = lines[i]
        if l.strip().startswith("```"):
            lang = l.strip()[3:].strip(); i += 1; buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"): buf.append(lines[i]); i += 1
            if lang == "mermaid" and images:
                im = images.pop(0); out.append(f'<figure><a href="{im}" target="_blank" title="Open full size"><img src="{im}" alt="diagram"></a></figure>'); i += 1; continue
            out.append("<pre>" + html.escape("\n".join(buf)) + "</pre>"); i += 1; continue
        if l.strip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c): rows.append(cells)
                i += 1
            if rows:
                out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
                           + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table>")
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", l)
        if m: out.append(f"<h{min(len(m.group(1)) + 2, 6)}>{inline(m.group(2))}</h{min(len(m.group(1)) + 2, 6)}>"); i += 1; continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", l):
            items = []
            while i < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]):
                ind = len(lines[i]) - len(lines[i].lstrip()); txt = re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]); i += 1
                while i < len(lines) and lines[i].strip() and not re.match(r"^\s*([-*]|\d+\.)\s+|^\s*\||^#", lines[i]) and lines[i].startswith(" "):
                    txt += " " + lines[i].strip(); i += 1
                items.append(f'<li style="margin-left:{ind * 0.6}em">{inline(txt)}</li>')
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        if not l.strip(): i += 1; continue
        buf = [l.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^\s*([-*]|\d+\.)\s+|^\s*\||^#|^\s*```", lines[i]): buf.append(lines[i].strip()); i += 1
        out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "\n".join(out)
key, sections, tabs = {}, [], []
for n, (slug, name) in enumerate(COS):
    r, rp = assemble(slug)
    arms = ["R", "Rp"]; random.Random(f"E-073-{slug}").shuffle(arms)
    labels = dict(zip("AB", arms)); key[slug] = labels
    texts = {"R": r, "Rp": rp}
    imgs = {a: render(slug, a, texts[a]) for a in texts}
    panels = "".join(
        f'<div class="panel"><div class="ph">{name} · Version {lab} <span>{len(re.sub(r"```mermaid.*?```", "", texts[a], flags=re.S).split())} words</span></div>'
        f'<div class="doc">{md(texts[a], imgs[a])}</div></div>' for lab, a in labels.items())
    form = f'<div class="panel rate"><div class="ph">Your rating · {name}</div><div class="doc">'
    form += '<p class="hint">Score each version from 1 (poor) to 10 (excellent). Click a diagram to open it full size.</p>'
    for q, text in QS:
        form += (f'<div class="q"><p>{html.escape(text)}</p><div class="pair">'
                 + "".join(f'<label>{lab} <select name="{slug}-{q}-{lab}"><option value=""></option>' + "".join(f"<option>{k}</option>" for k in range(1, 11)) + "</select></label>" for lab in "AB")
                 + "</div></div>")
    form += ('<div class="q"><p>4. Which would you hand over?</p><div class="pair">'
             + "".join(f'<label><input type="radio" name="{slug}-prefer" value="{lab}"> {lab}</label>' for lab in "AB") + "</div></div>"
             + f'<textarea name="{slug}-notes" rows="5" placeholder="Notes (optional): what made the difference"></textarea>'
             + (f'<p class="next"><button data-tab="{COS[n + 1][0]}">Next: {COS[n + 1][1]} →</button></p>' if n + 1 < len(COS) else '<p class="next"><button id="show2">Done: show results</button></p>')
             + "</div></div>")
    sections.append(f'<section class="co" id="co-{slug}"{"" if n == 0 else " hidden"}>{panels}{form}</section>')
    tabs.append(f'<button class="tab{" on" if n == 0 else ""}" data-tab="{slug}">{name}</button>')
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Blind rating, round 2</title>
<style>
*{{box-sizing:border-box}} html,body{{height:100%;margin:0}}
body{{font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#1d1d1f;background:#f3f2ee;display:flex;flex-direction:column}}
header{{display:flex;align-items:center;gap:.75rem;padding:.55rem 1rem;background:#fff;border-bottom:1px solid #e0ddd5;flex:0 0 auto}}
header h1{{font-size:1rem;margin:0 1rem 0 0;font-weight:600}} header .sp{{flex:1}} header small{{color:#6b6b6b}}
.tab{{font:inherit;padding:.35rem .9rem;border:1px solid #d4d0c6;border-radius:999px;background:#fff;cursor:pointer}} .tab.on{{background:#1d1d1f;color:#fff;border-color:#1d1d1f}}
button{{font:inherit;padding:.4rem .85rem;border-radius:6px;border:1px solid #bbb;background:#fff;cursor:pointer}}
.co{{flex:1 1 auto;display:grid;grid-template-columns:1fr 1fr 20rem;gap:.75rem;padding:.75rem;min-height:0}} .co[hidden]{{display:none}}
.panel{{background:#fff;border:1px solid #e0ddd5;border-radius:10px;display:flex;flex-direction:column;min-height:0}}
.ph{{flex:0 0 auto;padding:.55rem 1rem;border-bottom:1px solid #eee;font-weight:600;background:#faf9f6;border-radius:10px 10px 0 0}} .ph span{{font-weight:400;color:#6b6b6b;font-size:.85rem;margin-left:.4rem}}
.doc{{flex:1 1 auto;overflow-y:auto;padding:.4rem 1.1rem 2rem}}
.doc h3{{font-size:1.15rem}} .doc h4,.doc h5{{font-size:1rem}}
table{{border-collapse:collapse;width:100%;font-size:.85rem;margin:.6rem 0}} th,td{{border:1px solid #e4e2dc;padding:.3rem .45rem;text-align:left;vertical-align:top}} th{{background:#f3f2ee}}
pre{{background:#f3f2ee;padding:.6rem;border-radius:6px;overflow-x:auto;font-size:.78rem}} code{{font-size:.88em}}
figure{{margin:.8rem 0}} figure img{{max-width:100%;height:auto;border:1px solid #eee;border-radius:6px;background:#fff;cursor:zoom-in}}
.rate .doc{{padding-top:.6rem}} .hint{{font-size:.85rem;color:#6b6b6b}} .q{{border-top:1px solid #f0eee8;padding:.5rem 0}} .q p{{margin:.2rem 0 .45rem;font-size:.88rem}}
.pair{{display:flex;gap:1.2rem}} select{{font:inherit;padding:.15rem .3rem}} textarea{{width:100%;font:inherit;margin-top:.5rem}}
.next{{margin-top:.8rem}}
#res{{position:fixed;inset:auto 1rem 1rem auto;width:28rem;background:#fff;border:1px solid #ccc;border-radius:10px;padding:1rem;box-shadow:0 6px 30px rgba(0,0,0,.15)}} #res[hidden]{{display:none}}
#out{{width:100%;height:8rem;font:12px monospace}}
@media (max-width:1100px){{.co{{grid-template-columns:1fr;overflow-y:auto}} .panel{{min-height:70vh}}}}
</style></head><body>
<header><h1>Blind rating, round 2</h1>{''.join(tabs)}<small>Two versions of one design, A and B in a random order. Read side by side, then rate on the right.</small><span class="sp"></span><button id="show">Show results</button></header>
{''.join(sections)}
<div id="res" hidden><p style="margin-top:0">Copy this and paste it into the chat.</p><textarea id="out" readonly></textarea><p><button id="copy">Copy</button> <button id="close">Close</button></p></div>
<script>
const KEY='e073-ratings';const st=JSON.parse(localStorage.getItem(KEY)||'{{}}');
document.querySelectorAll('select,textarea[name],input[type=radio]').forEach(el=>{{
  const v=st[el.name]; if(v!==undefined){{ if(el.type==='radio') el.checked=(el.value===v); else el.value=v; }}
  el.addEventListener('change',()=>{{ st[el.name]=el.value; localStorage.setItem(KEY,JSON.stringify(st)); }});
  if(el.tagName==='TEXTAREA') el.addEventListener('input',()=>{{ st[el.name]=el.value; localStorage.setItem(KEY,JSON.stringify(st)); }});
}});
function tab(slug){{ document.querySelectorAll('.co').forEach(s=>s.hidden=(s.id!=='co-'+slug));
  document.querySelectorAll('.tab').forEach(b=>b.classList.toggle('on',b.dataset.tab===slug)); }}
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>tab(b.dataset.tab));
function results(){{ const r={{experiment:'E-073'}};
  {json.dumps([s for s, _ in COS])}.forEach(c=>{{ r[c]={{prefer:st[c+'-prefer']||null,notes:st[c+'-notes']||''}};
    ['overall','opening','diagrams'].forEach(q=>{{ r[c][q]={{}}; ['A','B'].forEach(l=>r[c][q][l]=st[c+'-'+q+'-'+l]?Number(st[c+'-'+q+'-'+l]):null); }}); }});
  document.getElementById('out').value=JSON.stringify(r); document.getElementById('res').hidden=false; }}
document.getElementById('show').onclick=results; const s2=document.getElementById('show2'); if(s2) s2.onclick=results;
document.getElementById('copy').onclick=()=>{{ const o=document.getElementById('out'); o.select(); document.execCommand('copy'); }};
document.getElementById('close').onclick=()=>document.getElementById('res').hidden=true;
</script></body></html>"""
L.mkdir(exist_ok=True)
(L / "rate.html").write_text(page); (L / "key.json").write_text(json.dumps(key))
print("page written")
