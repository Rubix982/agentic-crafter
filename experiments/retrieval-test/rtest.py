#!/usr/bin/env python3
"""E-018 retrieval test. Usage:
  rtest.py prep    gold summary from E-016 + index lines of the 102 new cards
  rtest.py run     top-15 ranks of gold cards, 132-card set vs 234-card set
Ranking copies lookup.py search: count of query words found as substrings
anywhere in the card text, ties broken by id descending, top 15."""
import pathlib, re, sys
W = pathlib.Path(__file__).resolve().parent.parent
BRAIN = W.parent / "system-design-brain" / "cards"  # repo top level (E-026); W is experiments/ since E-027
BS = W / "brainstorm"
OLD_COUNT = {"sre": 15, "ddia": 15, "sdi": 13, "ddd": 15, "bsrs": 15}  # first N per prefix existed at E-016
STOP = set("""the and for with that this from into then than are was were not but
its it's own any all can each per when what which who how one two get got has have had
use used using via out off too also only never ever every them they their there here
does done don't won't can't before after while about over under more most less much
such some same other else just may might must should would could will shall""".split())

def cards():
    out = {}
    for f in sorted(BRAIN.glob("*.md")):
        for block in re.split(r"\n### ", f.read_text())[1:]:
            out[block.split("\n", 1)[0].strip()] = block
    return out

def old_ids(cs):
    seen, old = {}, set()
    for cid in cs:
        p = cid.split(".")[0]
        seen[p] = seen.get(p, 0) + 1
        if seen[p] <= OLD_COUNT.get(p, 10**6):
            old.add(cid)
    return old

def points():
    pts = {}
    for line in (BS / "before-books.md").read_text().splitlines():
        m = re.match(r"^([AB]\d+)\. (.+)$", line)
        if m: pts[m.group(1)] = m.group(2)
    return pts

def gold_e016():
    g = {}
    for line in (BS / "results.md").read_text().splitlines():
        m = re.match(r"^\| ([AB]\d+) \| (\w+) \|.*\| ([^|]*) \|\s*$", line)
        if m:
            g[m.group(1)] = [c.split("(")[0].strip() for c in m.group(3).split(",") if "." in c]
    return g

def gold_new():
    g, f = {}, W / "retrieval-test" / "gold_new.md"
    for line in f.read_text().splitlines():
        m = re.match(r"^([AB]\d+): (.*)$", line)
        if m:
            g[m.group(1)] = [c.strip() for c in m.group(2).split(",") if "." in c]
    return g

def query(text):
    return [w for w in re.findall(r"[a-z][a-z'-]{2,}", text.lower()) if w not in STOP]

def rank_bm25(words, subset, k1=1.2, b=0.75):
    import math
    low = {cid: blk.lower() for cid, blk in subset.items()}
    n = len(low); avg = sum(map(len, low.values())) / n
    df = {w: sum(w in blk for blk in low.values()) for w in set(words)}
    scores = []
    for cid, blk in low.items():
        s = 0.0
        for w in words:
            tf = blk.count(w)
            if tf:
                idf = math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5))
                s += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(blk) / avg))
        if s: scores.append((-s, cid))
    return {cid: i + 1 for i, (s, cid) in enumerate(sorted(scores))}

RANK = None
def rank(words, subset):
    if RANK == "bm25": return rank_bm25(words, subset)
    hits = sorted(((sum(w in b.lower() for w in words), cid) for cid, b in subset.items()), reverse=True)
    return {cid: i + 1 for i, (n, cid) in enumerate(hits) if n}

def main(cmd):
    cs = cards(); old = old_ids(cs); g = gold_e016(); pts = points()
    assert len(cs) == 234 and len(old) == 132, (len(cs), len(old))
    if cmd == "prep":
        missing = [c for v in g.values() for c in v if c not in cs]
        print(f"points {len(pts)}; with E-016 cards {sum(1 for v in g.values() if v)}; links {sum(map(len, g.values()))}; missing ids {missing}")
        for cid, b in cs.items():
            if cid not in old:
                ask = re.search(r"^- ask: (.+)$", b, re.M).group(1)
                print(f"{cid} | {re.sub(r'\s*\([^)]*\)\s*$', '', ask)[:110]}")
        return
    gn = gold_new()
    sets = {"132": {c: cs[c] for c in old}, "234": cs}
    tally = {k: [0, 0] for k in ("old@132", "old@234", "new@234")}
    rows = []
    for pt, text in pts.items():
        q = query(text)
        r132, r234 = rank(q, sets["132"]), rank(q, sets["234"])
        cells = []
        for c in g.get(pt, []):
            a, b = r132.get(c), r234.get(c)
            for key, rk in (("old@132", a), ("old@234", b)):
                tally[key][1] += 1; tally[key][0] += bool(rk and rk <= 15)
            cells.append(f"{c} {a}->{b}")
        for c in gn.get(pt, []):
            b = r234.get(c)
            tally["new@234"][1] += 1; tally["new@234"][0] += bool(b and b <= 15)
            cells.append(f"NEW {c} {b}")
        rows.append(f"{pt} ({len(q)}w): " + "; ".join(cells))
    print("\n".join(rows)); print()
    for k, (hit, n) in tally.items():
        print(f"{k}: {hit}/{n} in top 15 = {100*hit/n:.0f}%" if n else f"{k}: none")

if __name__ == "__main__":
    if len(sys.argv) > 2: RANK = sys.argv[2]
    main(sys.argv[1] if len(sys.argv) > 1 else "prep")
