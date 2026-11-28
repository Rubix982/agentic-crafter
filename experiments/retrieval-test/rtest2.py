#!/usr/bin/env python3
"""E-019 retrieval test at 282 cards. Usage: rtest2.py
Card sets are rebuilt by per-prefix counts in file order (132 = E-016's set,
234 = card 8/9's set, all = now). Ranking is the BM25 used by lookup.py search
(substring counts, k1 1.2, b 0.75, ties by id ascending), with IDF computed
within each card set. Two query styles per frozen point:
  long  = every content word of the point (as in rtest.py)
  short = the 3 words most specific to the point: highest IDF across the 41
          points (ties: longer word, then alphabetical). Chosen without cards."""
import importlib.util, math, pathlib, re
W = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("lk", W.parent / "system-design-brain" / "lookup.py")  # repo top level (E-026); W is experiments/ since E-027
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
rt_spec = importlib.util.spec_from_file_location("rt", W / "retrieval-test" / "rtest.py")
rt = importlib.util.module_from_spec(rt_spec); rt_spec.loader.exec_module(rt)  # reuse STOP, points(), gold parsers

SETS = {
    "132": dict(sre=15, ddia=15, sdi=13, ddd=15, bsrs=15, accelerate=6, microservices=4),
    "234": dict(sre=61, ddia=34, sdi=31, ddd=27, bsrs=22, accelerate=6, microservices=4),
}
NEW_PREFIXES = {"saas", "localfirst", "bl", "llm", "dora", "aip"}

def subset(cs, counts):
    seen, out = {}, {}
    for cid, b in cs.items():
        p = cid.split(".")[0]; seen[p] = seen.get(p, 0) + 1
        if p in NEW_PREFIXES: continue
        if seen[p] <= counts.get(p, 10**6): out[cid] = b
    return out

def bm25(words, cards, k1=1.2, b=0.75):
    low = {c: t.lower() for c, t in cards.items()}
    n = len(low); avg = sum(map(len, low.values())) / n
    df = {w: sum(w in t for t in low.values()) for w in set(words)}
    sc = []
    for c, t in low.items():
        s = sum(math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5)) * t.count(w) * (k1 + 1)
                / (t.count(w) + k1 * (1 - b + b * len(t) / avg)) for w in words if w in t)
        if s: sc.append((-s, c))
    return {c: i + 1 for i, (s, c) in enumerate(sorted(sc))}

def gold_file(name):
    g = {}
    for line in (W / "retrieval-test" / name).read_text().splitlines():
        m = re.match(r"^([AB]\d+): (.*)$", line)
        if m: g[m.group(1)] = [c.strip() for c in m.group(2).split(",") if "." in c]
    return g

def main():
    cs = lk.cards(); assert len(cs) == 282, len(cs)
    sets = {k: subset(cs, v) for k, v in SETS.items()}; sets["282"] = cs
    assert len(sets["132"]) == 132 and len(sets["234"]) == 234, (len(sets["132"]), len(sets["234"]))
    pts = rt.points()
    longq = {p: rt.query(t) for p, t in pts.items()}
    dfp = {}
    for ws in longq.values():
        for w in set(ws): dfp[w] = dfp.get(w, 0) + 1
    shortq = {p: sorted(set(ws), key=lambda w: (-math.log(len(pts) / dfp[w]), -len(w), w))[:3] for p, ws in longq.items()}
    golds = {"e016": rt.gold_e016(), "new": gold_file("gold_new.md"), "newer": gold_file("gold_newer.md")}
    print("short queries:", "; ".join(f"{p}={' '.join(q)}" for p, q in shortq.items()))
    print()
    rows = []
    for setname, cards in sets.items():
        for style, Q in (("long", longq), ("short", shortq)):
            ranks = {p: bm25(Q[p], cards) for p in pts}
            for gname, g in golds.items():
                links = [(p, c) for p, cl in g.items() for c in cl if c in cards]
                if not links: continue
                hit = sum(1 for p, c in links if ranks[p].get(c, 99) <= 15)
                rows.append((setname, style, gname, hit, len(links)))
                if setname == "282" and gname == "newer":
                    print(f"newer @282 {style}: " + "; ".join(f"{p}:{c.split('.',1)[1]}={ranks[p].get(c,'-')}" for p, c in links))
    print()
    for s, st, g, h, n in rows:
        print(f"cards {s:>3}  {st:5}  gold {g:5}: {h}/{n} = {100*h/n:.0f}%")

if __name__ == "__main__":
    main()
