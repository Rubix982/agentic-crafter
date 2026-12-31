#!/usr/bin/env python3
"""Score each check in check.py on labelled bad examples and on the reference passages, by the rule frozen in E-086.

  calibrate.py            print the scores and the level each check earns
  calibrate.py --write    also write check_levels.json and experiments/writing-check/results.md (refused if any example is missing)

Rule (frozen 2026-12-31 before any run): h = share of the bad items labelled with a check's fault that it flags; g = its
flags per 1,000 words on the good set (the reference passages except Orwell's Ecclesiastes, plus the King James verse);
b = the same on all bad items. WARN if h >= 2/3 and g <= 3; NOTE if b > 2g and g > 3; otherwise DROP. A check with no
labelled bad items is WARN if g <= 3, else NOTE."""
import importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
P, C = load("passages"), load("check")

def fixture_rows():
    lines = [l for l in (HERE / "check_fixtures.tsv").read_text().split("\n") if l and not l.startswith("#")]
    cols = lines[0].split("\t"); return [dict(zip(cols, l.split("\t"))) for l in lines[1:]]

def text_of(row):
    """The item's text, cut from its source; None if the source is not on this machine."""
    if not (P.SRC / f"{row['source']}.txt").exists():
        pub = P.PUBLIC / f"{row.get('id', '')}.txt"
        return pub.read_text().split("\n\n", 1)[1] if pub.exists() else None
    return P.cut({"id": row.get("id", row.get("first", "")[:30]), **row})[0]

def score():
    good, bad, missing = [], [], []
    for r in P.rows():
        if r["id"] == "orwell-ecclesiastes": continue
        t = text_of(r); (good.append((r["id"], t)) if t else missing.append(r["id"]))
    for r in fixture_rows():
        t = text_of(r)
        if t is None: missing.append(f"{r['label']}: {r['first'][:30]}"); continue
        (good if r["label"] == "good" else bad).append((r["label"] if r["label"] != "good" else "kjv", t))
    def flags(items, check): return sum(1 for _, t in items for f in C.findings(t, [check]) if f[0] == check)
    def wc(items): return sum(len(C.words(t)) for _, t in items) or 1
    out = {}
    for check in C.LEVELS:
        labelled = [(l, t) for l, t in bad if l == check]
        hit = sum(1 for _, t in labelled if any(f[0] == check for f in C.findings(t, [check])))
        h = hit / len(labelled) if labelled else None
        g = 1000 * flags(good, check) / wc(good); b = 1000 * flags(bad, check) / wc(bad)
        if h is None: level = "WARN" if g <= 3 else "NOTE"
        elif h >= 2 / 3 and g <= 3: level = "WARN"
        elif b > 2 * g and g > 3: level = "NOTE"
        else: level = "DROP"
        out[check] = {"hit": f"{hit}/{len(labelled)}", "h": h, "g": round(g, 2), "b": round(b, 2), "level": level}
    return out, good, bad, missing

def main(a):
    out, good, bad, missing = score()
    print(f"good set: {len(good)} items, {sum(len(C.words(t)) for _, t in good)} words; bad items: {len(bad)}; missing: {len(missing)}")
    for k, v in out.items(): print(f"  {k:15} hit {v['hit']:5}  good {v['g']:6}/1000w  bad {v['b']:6}/1000w  -> {v['level']}")
    for m in missing: print("  missing:", m)
    if "--write" in a:
        if missing: sys.exit("refused: some examples are not on this machine, so the levels would not match the frozen rule")
        (HERE / "check_levels.json").write_text(json.dumps({k: v["level"] for k, v in out.items()}, indent=1) + "\n")
        R = HERE.parent / "experiments/writing-check"; R.mkdir(parents=True, exist_ok=True)
        lines = ["# E-086 · Which writing rules can code check: calibration", "",
                 "Written by `writing-brain/calibrate.py --write`; the rule is in its docstring and in ticket E-086, frozen before any run.",
                 f"Good set: {len(good)} texts, {sum(len(C.words(t)) for _, t in good)} words (the reference passages except Orwell's Ecclesiastes, plus the King James verse). "
                 f"Bad set: {len(bad)} examples the sources label as bad (check_fixtures.tsv).", "",
                 "| Check | Labelled bad examples flagged | Flags per 1,000 words, good set | Flags per 1,000 words, bad set | Level |", "|---|---|---|---|---|"]
        for ck, v in out.items(): lines.append(f"| {ck} | {v['hit']} | {v['g']} | {v['b']} | {v['level']} |")
        lines += ["", "What each check flagged in the good set (first words only):", ""]
        for ck in out:
            hits = [f"{name}: {' '.join(f[3].split()[:6])}" for name, t in good for f in C.findings(t, [ck]) if f[0] == ck]
            lines.append(f"- {ck} ({len(hits)}): " + ("; ".join(hits) if hits else "none"))
        (R / "results.md").write_text("\n".join(lines) + "\n")
        print("levels -> check_levels.json; results -> experiments/writing-check/results.md")

if __name__ == "__main__":
    main(sys.argv)
