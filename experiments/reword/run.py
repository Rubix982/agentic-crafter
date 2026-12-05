#!/usr/bin/env python3
"""E-065: search with the old and the new wording of the 8 targets, on the development set (E-064) and the hold-out (design.md)."""
import csv, importlib.util, json, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("ss", ROOT / "experiments/search-stem/run.py"); ss = importlib.util.module_from_spec(spec); spec.loader.exec_module(ss)
cands = {str(x["id"]): x for x in json.load(open(ROOT / "experiments/public-briefs/sources/candidates-system.json"))}
dev = {l.split("\t")[0]: [c.strip() for c in l.split("\t")[1].split(",")] for l in (ROOT / "experiments/search-public/expected.tsv").read_text().splitlines()[1:]}
hold = {r["question_id"]: [c.strip() for c in r["expected_cards"].split(",")] for r in csv.DictReader(open(H / "expected-holdout.tsv"), delimiter="\t")}
rew = {r["id"]: (r["old_ask"], r["new_ask"]) for r in csv.DictReader(open(H / "rewording.tsv"), delimiter="\t")}
old = ss.lk.cards(); new = dict(old)
for cid, (o, n) in rew.items():
    assert old[cid].count(o) == 1, cid; new[cid] = old[cid].replace(o, n)
def run(corpus, qs):
    low = {c: b.lower() for c, b in corpus.items()}; n, avg = len(low), sum(map(len, low.values())) / len(low)
    res = {}
    for qid, gold in qs.items():
        r = ss.bm25(ss.query(cands[qid]["title"] + "\n\n" + cands[qid]["text"], "base"), low, n, avg)
        res[qid] = [(g, (r.index(g) + 1) if g in r else None) for g in gold]
    return res
out = []
for name, qs in (("development (E-064, fitted)", dev), ("hold-out", hold)):
    for label, corpus in (("old", old), ("new", new)):
        res = run(corpus, qs); top = sum(1 for v in res.values() for g, r in v if r and r <= 20)
        tgt = [(qid, g, r) for qid, v in res.items() for g, r in v if g in rew]
        out.append(f"{name:28} {label}: top-20 {top}/{sum(map(len, qs.values()))}; target links: " + ", ".join(f"{g}@{r}" for _, g, r in tgt))
print("\n".join(out)); (H / "results.txt").write_text("\n".join(out) + "\n")
