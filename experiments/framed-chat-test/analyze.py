"""E-012: unblind grades and compute the [E-005] measures by condition, with noise."""
import itertools, json, pathlib, statistics as st

ROOT = pathlib.Path(__file__).resolve().parent
T1 = ROOT.parent / "greenfield-cue-test"
BRIEFS = ["b1-clinic", "b2-drop", "b3-fleet", "b4-waitlist", "b5-foodbank", "b6-notify"]
W = {"critical": 2, "important": 1}


def wmean(vals, items):
    return sum(W[i["weight"]] * vals[i["id"]] for i in items) / sum(W[i["weight"]] for i in items)


def cmean(vals, items):
    c = [vals[i["id"]] for i in items if i["weight"] == "critical"]
    return sum(c) / len(c)


def words(chat):
    return sum(len((ROOT / "runs" / chat / f"reply{k}.md").read_text().split()) for k in range(1, 6))


def main():
    key = json.loads((ROOT / "analysis/key.json").read_text())
    rows, item_rows = [], []
    for b in BRIEFS:
        rub = json.loads((T1 / "rubrics" / f"{b}.json").read_text())["items"]
        g = json.loads((ROOT / "grades" / f"{b}.json").read_text())
        rank = {x: i + 1 for i, x in enumerate(g["ranking"])}
        for x, a in g["chats"].items():
            chat = key[b][x]
            it = a["items"]
            best = {i: v["best"] for i, v in it.items()}
            b14 = {i: v["best_1_4"] for i, v in it.items()}
            wu = {i: v["writeup"] for i, v in it.items()}
            raised = [i["id"] for i in rub if b14[i["id"]] >= 0.5]
            ap = list(a["applied"].values())
            rows.append(dict(brief=b, chat=chat, cond="c" + chat.split("__c")[1][0],
                             crit=cmean(best, rub), weighted=wmean(best, rub),
                             crit_1_4=cmean(b14, rub), weighted_1_4=wmean(b14, rub),
                             applied=sum(ap) / len(ap) if ap else None,
                             writeup_crit=cmean(wu, rub),
                             writeup_raised=(sum(wu[i] for i in raised) / len(raised)) if raised else None,
                             prop=a["proportionality"], errors=len(a["errors"]), rank=rank[x], words=words(chat)))
            for i in rub:
                item_rows.append(dict(brief=b, cond=rows[-1]["cond"], item=i["id"], weight=i["weight"],
                                      best=best[i["id"]], first=it[i["id"]]["first"], writeup=wu[i["id"]]))
        for y, a in g["single"].items():
            rows.append(dict(brief=b, chat=key[b][y], cond="single", crit=cmean(a["items"], rub),
                             weighted=wmean(a["items"], rub), prop=a["proportionality"], errors=len(a["errors"])))
            for i in rub:
                item_rows.append(dict(brief=b, cond="single", item=i["id"], weight=i["weight"], best=a["items"][i["id"]]))

    measures = ["crit", "weighted", "crit_1_4", "weighted_1_4", "applied", "writeup_crit", "writeup_raised", "prop", "errors", "rank", "words"]
    conds = ["single", "c1", "c2"]

    def cell(cond, b=None):
        return [r for r in rows if r["cond"] == cond and (b is None or r["brief"] == b)]

    def mean(rs, m):
        v = [r[m] for r in rs if r.get(m) is not None]
        return st.mean(v) if v else None

    def noise(m):
        gaps = []
        for b in BRIEFS:
            for c in ("c1", "c2"):
                v = [r[m] for r in cell(c, b) if r.get(m) is not None]
                if len(v) >= 2:
                    gaps.append(st.mean(abs(p - q) for p, q in itertools.combinations(v, 2)))
        return st.mean(gaps) if gaps else None

    f = lambda v: "—" if v is None else f"{v:.3f}"
    out = ["# Framed chat test (T-001) — results", "", "## Overall", "",
           "| measure | single-shot plain (Y) | framed plain (c1) | framed ledger (c2) | c1 − single | c2 − c1 | noise |",
           "|---|---|---|---|---|---|---|"]
    for m in measures:
        v = {c: mean(cell(c), m) for c in conds}
        d1 = None if v["single"] is None or v["c1"] is None else v["c1"] - v["single"]
        d2 = None if v["c1"] is None or v["c2"] is None else v["c2"] - v["c1"]
        out.append(f"| {m} | {f(v['single'])} | {f(v['c1'])} | {f(v['c2'])} | {f(d1)} | {f(d2)} | {f(noise(m))} |")
    for m in ["crit", "crit_1_4", "applied", "writeup_crit", "prop"]:
        out += ["", f"## Per brief: {m}", "", "| brief | single | c1 | c2 | c1 samples | c2 samples |", "|---|---|---|---|---|---|"]
        for b in BRIEFS:
            s1 = [f(r[m]) for r in cell("c1", b)]
            s2 = [f(r[m]) for r in cell("c2", b)]
            out.append(f"| {b} | {f(mean(cell('single', b), m))} | {f(mean(cell('c1', b), m))} | {f(mean(cell('c2', b), m))} | {', '.join(s1)} | {', '.join(s2)} |")
    out += ["", "## Critical items: mean best credit by condition", "", "| brief | item | single | c1 | c2 | c1 first reply | c1 write-up | c2 write-up |", "|---|---|---|---|---|---|---|---|"]
    for b in BRIEFS:
        crit_ids = sorted({r["item"] for r in item_rows if r["brief"] == b and r["weight"] == "critical"}, key=lambda s: int(s[1:]))
        for i in crit_ids:
            sel = lambda c, k: [r[k] for r in item_rows if r["brief"] == b and r["item"] == i and r["cond"] == c and r.get(k) is not None]
            firsts = sel("c1", "first")
            out.append(f"| {b} | {i} | {f(st.mean(sel('single','best')))} | {f(st.mean(sel('c1','best')))} | {f(st.mean(sel('c2','best')))} | {firsts} | {f(st.mean(sel('c1','writeup')))} | {f(st.mean(sel('c2','writeup')))} |")
    (ROOT / "analysis/summary.md").write_text("\n".join(out) + "\n")
    (ROOT / "analysis/rows.json").write_text(json.dumps({"rows": rows, "items": item_rows}, indent=1))
    print("\n".join(out[:20]))


if __name__ == "__main__":
    main()
