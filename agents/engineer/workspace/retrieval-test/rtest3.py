#!/usr/bin/env python3
"""E-024 search check at 327 cards. Usage: rtest3.py
(A) E-019's 41 frozen points, long queries, at 327 cards and at the 282 subset
    (prefixes added since E-019 removed), same card text: crowding check.
(B) gold_e024.md: queries taken from baseline answers written before the new
    cards existed; top-15 recall at 327. U-lines: user's own words, unscored.
BM25 and query cleaning are rtest2's (same as lookup.py search)."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rt2", H / "rtest2.py")
rt2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt2)
rt, lk, bm25 = rt2.rt, rt2.lk, rt2.bm25
ADDED = {"applied", "genai", "azai", "awsai", "ir", "gpu"}

def clean(line):
    line = re.sub(r"`[^`]*`", " ", line)
    while re.search(r"\([^()]*\)", line): line = re.sub(r"\([^()]*\)", " ", line)
    return re.sub(r"[*_]", " ", line)

def main():
    cs = lk.cards(); assert len(cs) == 327, len(cs)
    sub = {c: b for c, b in cs.items() if c.split(".")[0] not in ADDED}; assert len(sub) == 282, len(sub)
    pts = rt.points(); Q = {p: rt.query(t) for p, t in pts.items()}
    golds = {"e016": rt.gold_e016(), "new": rt2.gold_file("gold_new.md"), "newer": rt2.gold_file("gold_newer.md")}
    print("(A) frozen points, whole-point queries")
    for name, cards in (("282", sub), ("327", cs)):
        ranks = {p: bm25(Q[p], cards) for p in pts}
        for g, gl in golds.items():
            links = [(p, c) for p, cl in gl.items() for c in cl if c in cards]
            hit = sum(ranks[p].get(c, 99) <= 15 for p, c in links)
            print(f"  cards {name} gold {g:5}: {hit}/{len(links)} = {100*hit/len(links):.0f}%")
    print("\n(B) queries from answers written before the new cards")
    hit = tot = 0
    for line in (H / "gold_e024.md").read_text().splitlines():
        m = re.match(r"^(\w+) (\S+):(\d+): (.*)$", line)
        if m:
            qid, f, n, gold = m.groups()
            text = clean((H.parent / "ai-rerun" / f).read_text().splitlines()[int(n) - 1])
            r = bm25(rt.query(text), cs)
            cells = []
            for c in [x.strip() for x in gold.split(",")]:
                assert c in cs, c
                k = r.get(c, 99); tot += 1; hit += k <= 15
                cells.append(f"{c}={k if k < 99 else '-'}")
            print(f"  {qid:4} " + "; ".join(cells))
        u = re.match(r"^(U\d) \(user, unscored\): (.*)$", line)
        if u:
            r = bm25(rt.query(u.group(2)), cs); top = [c for c, k in sorted(r.items(), key=lambda x: x[1])[:15]]
            print(f"  {u.group(1)} gpu.* in top 15: {sum(c.startswith('gpu.') for c in top)}; top 5: {', '.join(top[:5])}")
    print(f"\n(B) recall at 15: {hit}/{tot} = {100*hit/tot:.0f}%")

if __name__ == "__main__":
    main()
