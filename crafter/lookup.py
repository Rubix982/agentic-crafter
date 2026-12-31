#!/usr/bin/env python3
"""Crafter: one entry point to every brain (system design, coding styles, company, diagrams, memory).

  lookup.py brains               each brain, its card count and what it covers
  lookup.py search TEXT...       the top cards in each brain for a task (BM25 within each brain; each clause of a
                                 mixed question is also searched, so one concern does not drown another)
  lookup.py show ID [ID...]      the full card, from the brain that owns it (with its checked-quote lines)

Brains are found next to this folder (in the repository, or in ~/.claude/skills when installed)."""
import importlib.util, math, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
BRAINS = ["system-design-brain", "coding-styles-brain", "company-brain", "diagrams-brain", "memory-brain", "writing-brain"]
STOP = set("""the and for with that this from into then than are was were not but its can each when what which who how one
get has have had use does done more most less much such some same other just may should would could will our your their
make keep want need about there here they them""".split())


def load(name):
    f = HERE.parent / name / "lookup.py"
    if not f.exists():
        return None
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), f)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def bm25(words, cards, k1=1.2, b=0.75):
    low = {c: t.lower() for c, t in cards.items()}
    n = len(low); avg = sum(map(len, low.values())) / max(n, 1)
    df = {w: sum(w in t for t in low.values()) for w in set(words)}
    sc = []
    for c, t in low.items():
        s = sum(math.log(1 + (n - df[w] + .5) / (df[w] + .5)) * t.count(w) * (k1 + 1)
                / (t.count(w) + k1 * (1 - b + b * len(t) / avg)) for w in words if w in t)
        if s: sc.append((-s, c))
    return [c for _, c in sorted(sc)]


def main(a):
    if len(a) < 2 or a[1] in ("-h", "--help"):
        print(__doc__); return
    cmd, args = a[1], a[2:]
    mods = {n: load(n) for n in BRAINS}
    mods = {n: m for n, m in mods.items() if m}
    if cmd == "brains":
        for n, m in mods.items():
            skill = (HERE.parent / n / "SKILL.md").read_text()
            d = re.search(r"^description: (.+)$", skill, re.M)
            print(f"{n} ({len(m.cards())} cards): {(d.group(1) if d else '')[:220]}...\n")
    elif cmd == "search":
        text = " ".join(args).lower()
        toks = lambda t: [w for w in re.findall(r"[a-z][a-z'-]{2,}", t) if w not in STOP]
        words = toks(text)
        # a task often mixes several concerns; search each clause too, so one concern's words do not drown another's
        clauses = [toks(c) for c in re.split(r"[,;:.]| and | then | while ", text) if len(toks(c)) >= 2]
        for n, m in mods.items():
            cs = m.cards()
            lists = [bm25(words, cs)] + ([bm25(c, cs) for c in clauses] if len(clauses) > 1 else [])
            top = []
            for i in range(max(map(len, lists), default=0)):  # round-robin: whole question first, then each clause
                for lst in lists:
                    if i < len(lst) and lst[i] not in top: top.append(lst[i])
                if len(top) >= 5 + (len(lists) - 1): break
            top = top[:5 + (len(lists) - 1)]
            print(f"== {n} ({len(cs)} cards)")
            for c in top:
                ask = m.field(cs[c], "ask")
                print(f"  {c} | {ask[:110]}")
            if not top: print("  (nothing matched)")
    elif cmd == "show":
        for cid in args:
            owner = next((n for n, m in mods.items() if cid in m.cards()), None)
            if not owner:
                print(f"## {cid}: not found in any brain (run: lookup.py search <words>)"); continue
            print(subprocess.run([sys.executable, str(HERE.parent / owner / "lookup.py"), "show", cid], capture_output=True, text=True).stdout)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
