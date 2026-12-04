#!/usr/bin/env python3
"""E-038: baseline system-design search vs light stemming (S) vs stemming + synonyms (SY).
Reproduces system-design-brain/lookup.py `search` (BM25 over substring counts, k1=1.2, b=0.75).
Usage: python3 run.py"""
import importlib.util, json, math, pathlib, re
H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("lk", ROOT / "system-design-brain/lookup.py")
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
SYN = json.loads((H / "synonyms.json").read_text())

def words(text):
    return [w for w in re.findall(r"[a-z][a-z'-]{2,}", text.lower()) if w not in lk.STOP]

def stem(w):
    for suf, minlen in (("ies", 6), ("y", 5), ("ation", 8), ("ition", 8), ("ing", 6), ("ed", 5), ("es", 5)):
        if w.endswith(suf) and len(w) >= minlen:
            s = w[: -len(suf)]
            return s if len(s) >= 4 else w
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        s = w[:-1]; return s if len(s) >= 4 else w
    if w.endswith("e") and len(w) > 4:
        s = w[:-1]; return s if len(s) >= 4 else w
    return w

def query(text, variant):
    ws = words(text)
    if variant == "SY":
        ws = ws + [x for w in ws for x in SYN.get(w, [])]
    if variant in ("S", "SY"):
        ws = [stem(w) for w in ws]
    return ws

def bm25(ws, low, n, avg):
    df = {w: sum(w in t for t in low.values()) for w in set(ws)}
    scored = []
    for cid, t in low.items():
        s = sum(math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5)) * t.count(w) * 2.2
                / (t.count(w) + 1.2 * (0.25 + 0.75 * len(t) / avg)) for w in ws if w in t)
        if s: scored.append((-s, cid))
    return [c for _, c in sorted(scored)]

def main():
    cs = lk.cards(); low = {c: b.lower() for c, b in cs.items()}
    n, avg = len(low), sum(map(len, low.values())) / len(low)
    qs = []
    for l in (H / "questions.md").read_text().splitlines():
        if re.match(r"^Q\d+ \|", l):
            qid, text, gold = [x.strip() for x in l.split(" | ")]
            qs.append((qid, text, [g.strip() for g in gold.split(",")]))
    print(f"{n} cards, {len(qs)} questions, {sum(len(g) for _,_,g in qs)} expected links\n")
    tot = {}
    for v in ("base", "S", "SY"):
        h20 = h5 = 0; rows = []
        for qid, text, gold in qs:
            r = bm25(query(text, v), low, n, avg)
            ranks = [(r.index(g) + 1) if g in r else None for g in gold]
            h20 += sum(1 for x in ranks if x and x <= 20); h5 += sum(1 for x in ranks if x and x <= 5)
            rows.append(f"{qid}:" + ",".join(str(x) if x else "-" for x in ranks))
        tot[v] = (h20, h5)
        print(f"{v:4} top-20 {h20}/24  top-5 {h5}/24   " + " ".join(rows))
    return tot

if __name__ == "__main__":
    main()
