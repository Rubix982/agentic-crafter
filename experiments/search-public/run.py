#!/usr/bin/env python3
"""E-064: E-038's search harness on the 8 public questions (design.md). Questions read locally from public-briefs/sources."""
import importlib.util, json, pathlib, subprocess
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("ss", ROOT / "experiments/search-stem/run.py"); ss = importlib.util.module_from_spec(spec); spec.loader.exec_module(ss)
qs = {str(x["id"]): x for x in json.load(open(ROOT / "experiments/public-briefs/sources/selected-system.json"))}
exp = {l.split("\t")[0]: [c.strip() for c in l.split("\t")[1].split(",")] for l in (H / "expected.tsv").read_text().splitlines()[1:]}
cs = ss.lk.cards(); low = {c: b.lower() for c, b in cs.items()}; n, avg = len(low), sum(map(len, low.values())) / len(low)
out = [f"{n} cards, {len(exp)} questions, {sum(map(len, exp.values()))} expected links"]
for mode in ("title+body", "title"):
    for v in ("base", "S", "SY"):
        h20 = h5 = 0; rows = []
        for qid, gold in exp.items():
            text = qs[qid]["title"] + ("\n\n" + qs[qid]["text"] if mode == "title+body" else "")
            r = ss.bm25(ss.query(text, v), low, n, avg)
            ranks = [(r.index(g) + 1) if g in r else None for g in gold]
            h20 += sum(1 for x in ranks if x and x <= 20); h5 += sum(1 for x in ranks if x and x <= 5)
            rows.append(f"{qid}:" + ",".join(str(x) if x else "-" for x in ranks))
        out.append(f"{mode:10} {v:4} top-20 {h20}/21  top-5 {h5}/21   " + " ".join(rows))
# check: the harness's base ranking agrees with lookup.py search for one question
q = qs["461474"]; real = subprocess.run(["python3", str(ROOT / "system-design-brain/lookup.py"), "search", q["title"]], capture_output=True, text=True).stdout
mine = ss.bm25(ss.query(q["title"], "base"), low, n, avg)[:5]
out.append("harness top-5 for 461474 title: " + ", ".join(mine) + " | lookup.py search lists them: " + str(all(c in real for c in mine)))
print("\n".join(out)); (H / "results.txt").write_text("\n".join(out) + "\n")
