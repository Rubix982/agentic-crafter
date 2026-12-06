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
                out.append(f'<figure><img src="{images.pop(0)}" alt="diagram"></figure>'); i += 1; continue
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
key, sections = {}, []
for slug, name in COS:
    r, rp = assemble(slug)
    arms = ["R", "Rp"]; random.Random(f"E-073-{slug}").shuffle(arms)
    labels = dict(zip("AB", arms)); key[slug] = labels
    texts = {"R": r, "Rp": rp}
    imgs = {a: render(slug, a, texts[a]) for a in texts}
    designs = "".join(f'<article class="design" id="{slug}-{lab}"><h2>{name} · Version {lab}</h2><div class="words">{len(re.sub(r"```mermaid.*?```", "", texts[a], flags=re.S).split())} words</div>{md(texts[a], imgs[a])}</article>'
                      for lab, a in labels.items())
    nav = " · ".join(f'<a href="#{slug}-{lab}">Version {lab}</a>' for lab in "AB")
    form = f'<div class="rate"><h3>Your rating · {name}</h3>'
    for q, text in QS:
        form += f'<p class="crit">{html.escape(text)}</p>' + "".join(
            f'<label>Version {lab}: <select name="{slug}-{q}-{lab}"><option value="">score</option>' + "".join(f"<option>{n}</option>" for n in range(1, 11)) + "</select></label> " for lab in "AB")
    form += ('<div class="best">Which would you hand over? ' + "".join(f'<label><input type="radio" name="{slug}-prefer" value="{lab}"> {lab}</label> ' for lab in "AB") + "</div>"
             + f'<textarea name="{slug}-notes" rows="3" placeholder="Notes (optional): what made the difference"></textarea></div>')
    sections.append(f'<section class="company"><h1>{name}</h1><p class="nav">{nav} · <a href="#{slug}-rate">Rate</a></p>{designs}<div id="{slug}-rate">{form}</div></section>')
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Blind rating · first-release designs</title>
<style>
body{{font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#1d1d1f;background:#fafaf8;margin:0}}
main{{max-width:46rem;margin:0 auto;padding:2rem 1.25rem 6rem}}
h1{{font-size:1.7rem;margin:3rem 0 .3rem}} h2{{font-size:1.25rem;margin:0 0 .2rem}} h3{{font-size:1.05rem}} h4,h5,h6{{font-size:1rem}}
.intro{{background:#fff;border:1px solid #e4e2dc;border-radius:10px;padding:1rem 1.25rem}}
.design{{background:#fff;border:1px solid #e4e2dc;border-radius:10px;padding:1.25rem 1.5rem;margin:1.5rem 0}}
.words{{color:#6b6b6b;font-size:.85rem;margin-bottom:.8rem}} .nav{{font-size:.9rem}}
table{{border-collapse:collapse;width:100%;font-size:.9rem;margin:.8rem 0}} th,td{{border:1px solid #e4e2dc;padding:.35rem .5rem;text-align:left;vertical-align:top}} th{{background:#f3f2ee}}
pre{{background:#f3f2ee;padding:.75rem;border-radius:6px;overflow-x:auto;font-size:.8rem;line-height:1.4}} code{{font-size:.88em}}
.codelabel{{font-size:.78rem;color:#6b6b6b;margin-top:.8rem}}
details{{background:#fff;border:1px dashed #cfcac0;border-radius:10px;padding:.6rem 1rem;margin:1rem 0}} summary{{cursor:pointer;color:#4a4a4a}}
.rate{{background:#fffbea;border:1px solid #e8d98a;border-radius:10px;padding:1rem 1.25rem;margin:1.5rem 0}} .crit{{font-size:.9rem;color:#4a4a4a}}
select,textarea{{font:inherit}} textarea{{width:100%;box-sizing:border-box;margin-top:.6rem}} .best{{margin-top:.6rem}}
#out{{width:100%;height:9rem;font:13px monospace}} button{{font:inherit;padding:.45rem .9rem;border-radius:6px;border:1px solid #bbb;background:#fff;cursor:pointer}}
figure{{margin:1rem 0}} figure img{{max-width:100%;height:auto;border:1px solid #eee;border-radius:6px;background:#fff}}
</style></head><body><main>
<div class="intro"><h1 style="margin-top:0">Blind rating, round 2</h1>
<p>The same two companies as last time. For each, two versions of one first-release design, labelled A and B in a random order. Read both, then answer the three questions for each version and say which you would hand over. Your answers are kept in this browser as you go.</p>
<p>When both companies are rated, press <strong>Show results</strong> at the bottom and paste the text into the chat.</p></div>
{''.join(sections)}
<h1>Results</h1><p><button id="show">Show results</button> <button id="copy">Copy</button></p><textarea id="out" readonly></textarea>
</main><script>
const KEY='e073-ratings';const st=JSON.parse(localStorage.getItem(KEY)||'{{}}');
document.querySelectorAll('select,textarea[name],input[type=radio]').forEach(el=>{{
  const v=st[el.name]; if(v!==undefined){{ if(el.type==='radio') el.checked=(el.value===v); else el.value=v; }}
  el.addEventListener('change',()=>{{ st[el.name]=el.value; localStorage.setItem(KEY,JSON.stringify(st)); }});
  if(el.tagName==='TEXTAREA') el.addEventListener('input',()=>{{ st[el.name]=el.value; localStorage.setItem(KEY,JSON.stringify(st)); }});
}});
document.getElementById('show').onclick=()=>{{ const r={{experiment:'E-073'}};
  ['wonderly','webflow'].forEach(c=>{{ r[c]={{prefer:st[c+'-prefer']||null,notes:st[c+'-notes']||''}};
    ['overall','opening','diagrams'].forEach(q=>{{ r[c][q]={{}}; ['A','B'].forEach(l=>r[c][q][l]=st[c+'-'+q+'-'+l]?Number(st[c+'-'+q+'-'+l]):null); }}); }});
  document.getElementById('out').value=JSON.stringify(r); }};
document.getElementById('copy').onclick=()=>{{ const o=document.getElementById('out'); o.select(); document.execCommand('copy'); }};
</script></body></html>"""
L.mkdir(exist_ok=True)
(L / "rate.html").write_text(page); (L / "key.json").write_text(json.dumps(key))
print("page written; words per version:", {s: [len(t.split()) for t in assemble(s)] for s, _ in COS})
