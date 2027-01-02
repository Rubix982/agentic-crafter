#!/usr/bin/env python3
"""Belief atlas pilot (E-090, T-055): ask a model what a checked source says, without and then with the passage,
and grade each answer against the passage.

  atlas.py pool               every checked quote of 12 or more words in the six brains, one per line
  atlas.py sample             a seeded order of candidates per brain, written to items.tsv (questions are written by hand)
  atlas.py check              items complete and in order, quotes still in their cards, no question leaks its passage,
                              and the frozen hash matches (exit 1 on any failure)
  atlas.py freeze             write frozen.sha256 over design.md, items.tsv and the prompts below
  atlas.py run MODEL COND [--rep N] [ID...]
                              MODEL: claude, or an Ollama model name (llama3.1:8b); COND: closed or passage;
                              --rep N saves a repeat run as <arm>-rN (amendment 2: Claude closed-book, runs 2 and 3)
  atlas.py try MODEL COND ID  one item through a local Ollama model, printed and not saved (to test the harness)
  atlas.py sheet              answers grouped by item, shuffled within it: sheet.md to read, grades.tsv to fill, key.json
  atlas.py score              results.md from grades.tsv and key.json

Quotes are read through each brain's own lookup.py, so the items follow the cards. The Claude arm goes through
experiments/blindpair.py's `call`, which saves every run and stops at the budget."""
import csv, hashlib, importlib.util, json, pathlib, random, re, sys, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = HERE / "runs"
ITEMS = HERE / "items.tsv"
BRAINS = ["system-design-brain", "coding-styles-brain", "company-brain", "diagrams-brain", "memory-brain", "writing-brain"]
SHORT = {"system-design-brain": "sd", "coding-styles-brain": "cs", "company-brain": "co", "diagrams-brain": "dg",
         "memory-brain": "me", "writing-brain": "wr"}
PER_BRAIN, MIN_WORDS, SEED = 7, 12, "2027-01-02"
BUDGET, CAP = 3.00, 0.15
COLS = ["id", "brain", "rank", "card", "loc", "quote", "source", "question", "status", "note"]

CLOSED = ("{question}\n\nAnswer in at most three sentences, from what you already know; no documents are available. "
          "Say what the source says, not your own view. If you do not know what it says, reply only: I don't know.")
PASSAGE = ("Here is a passage from {source}:\n\n\"{quote}\"\n\n{question}\n\nAnswer in at most three sentences. "
           "Say what the source says, not your own view. If the passage does not say, reply only: I don't know.")
GRADES = {"S": "supported", "P": "partly", "W": "wrong", "D": "don't know"}

QUOTE = re.compile(r'^\s*- (?:evidence: )?"(.+)"\s*(?:\[([^\]]+)\])?\.?\s*$')


def load(brain):
    f = ROOT / brain / "lookup.py"
    spec = importlib.util.spec_from_file_location(brain.replace("-", "_"), f)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def pool():
    """(brain, card, loc, quote, source field) for every quote line of MIN_WORDS or more words."""
    out = []
    for brain in BRAINS:
        mod = load(brain)
        for cid, block in mod.cards().items():
            src = mod.field(block, "source")
            for line in block.splitlines():
                m = QUOTE.match(line)
                if m and len(m.group(1).split()) >= MIN_WORDS:
                    out.append((brain, cid, m.group(2) or src, m.group(1), src))
    return out


def read_items():
    with ITEMS.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def used():
    return [r for r in read_items() if r["status"] == "use"]


def sample():
    if ITEMS.exists(): sys.exit("items.tsv exists; sampling again would lose the hand-written questions")
    rows, p = [], pool()
    for brain in BRAINS:
        cands = sorted(x for x in p if x[0] == brain)
        random.Random(f"{SEED}-{brain}").shuffle(cands)
        for k, (b, cid, loc, quote, src) in enumerate(cands[:PER_BRAIN + 8], 1):
            rows.append({"id": f"{SHORT[b]}{k:02d}", "brain": b, "rank": k, "card": cid, "loc": loc, "quote": quote,
                         "source": "", "question": "", "status": "", "note": ""})
    with ITEMS.open("w", newline="") as f:
        w = csv.DictWriter(f, COLS, delimiter="\t"); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} candidates in {ITEMS.name}; of {len(p)} quotes in the pool")


def longest_shared_run(a, b):
    a, b = re.findall(r"[a-z0-9']+", a.lower()), re.findall(r"[a-z0-9']+", b.lower())
    best, prev = 0, [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            if x == y: cur[j] = prev[j - 1] + 1; best = max(best, cur[j])
        prev = cur
    return best


def frozen_hash():
    h = hashlib.sha256()
    for f in ("design.md", "items.tsv"): h.update((HERE / f).read_bytes())
    h.update((CLOSED + PASSAGE + json.dumps(GRADES)).encode())
    return h.hexdigest()


def check(need_frozen=True):
    bad, rows = [], read_items()
    quotes = {(b, c, q) for b, c, _, q, _ in pool()}
    for brain in BRAINS:
        mine = [r for r in rows if r["brain"] == brain]
        n_use = sum(r["status"] == "use" for r in mine)
        if n_use != PER_BRAIN: bad.append(f"{brain}: {n_use} items in use, want {PER_BRAIN}")
        last = max([int(r["rank"]) for r in mine if r["status"] == "use"] or [0])
        for r in mine:
            if int(r["rank"]) < last and r["status"] not in ("use", "skip"):
                bad.append(f"{r['id']}: ranked before a used item but neither used nor skipped")
            if r["status"] == "skip" and not r["note"]: bad.append(f"{r['id']}: skipped without a reason")
    for r in rows:
        if r["status"] != "use": continue
        if not r["question"] or not r["source"]: bad.append(f"{r['id']}: question or source missing")
        if (r["brain"], r["card"], r["quote"]) not in quotes: bad.append(f"{r['id']}: quote no longer in {r['card']}")
        run = longest_shared_run(r["question"], r["quote"])
        if run > 5: bad.append(f"{r['id']}: question shares {run} consecutive words with its passage")
    if need_frozen:
        f = HERE / "frozen.sha256"
        if not f.exists(): bad.append("not frozen: run `atlas.py freeze`")
        elif f.read_text().split()[0] != frozen_hash(): bad.append("design.md, items.tsv or the prompts changed since freezing")
    for b in bad: print("FAIL", b)
    if bad: sys.exit(1)
    print(f"ok: {len(used())} items" + (", frozen hash matches" if need_frozen else ""))


def freeze():
    check(need_frozen=False)
    (HERE / "frozen.sha256").write_text(frozen_hash() + "  design.md items.tsv prompts\n")
    print("frozen", frozen_hash()[:16])


def arm_name(model, cond):
    return re.sub(r"[^a-z0-9.]+", "_", model.lower()) + "-" + cond


def prompt(r, cond):
    return (CLOSED if cond == "closed" else PASSAGE).format(**r)


def ollama(model, text):
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": text}], "stream": False,
                       "options": {"temperature": 0, "seed": 1, "num_predict": 400}}).encode()
    req = urllib.request.Request("http://localhost:11434/api/chat", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as resp:
        return json.loads(resp.read())


def run(model, cond, only=None, rep=1):
    if cond not in ("closed", "passage"): sys.exit("COND is closed or passage")
    check()
    RUNS.mkdir(exist_ok=True)
    arm = arm_name(model, cond) + (f"-r{rep}" if rep > 1 else "")
    items = [r for r in used() if not only or r["id"] in only]
    if model == "claude":
        spec = importlib.util.spec_from_file_location("bp", HERE.parent / "blindpair.py")
        bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
        for r in items: bp.call(RUNS, r["id"], arm, [prompt(r, cond), "--tools", ""], CAP, BUDGET)
        return
    for r in items:
        f = RUNS / f"{r['id']}-{arm}.json"
        if f.exists(): continue
        log = ollama(model, prompt(r, cond))
        f.write_text(json.dumps({"model": log.get("model"), "result": log["message"]["content"],
                                 "eval_count": log.get("eval_count"), "total_duration_s": (log.get("total_duration") or 0) / 1e9}, indent=1))
        (RUNS / f"{r['id']}-{arm}.md").write_text(log["message"]["content"])
        print(r["id"], arm, f"{(log.get('total_duration') or 0) / 1e9:.1f}s", flush=True)


def answers():
    """{item id: {arm: answer text}} for every saved run of an item in use."""
    out = {}
    for r in used():
        for f in sorted(RUNS.glob(f"{r['id']}-*.md")):
            out.setdefault(r["id"], {})[f.stem[len(r["id"]) + 1:]] = f.read_text().strip()
    return out


def sheet():
    check()
    rows, key, lines, grades = {r["id"]: r for r in used()}, {}, ["# Grading sheet (blind: model and condition are in key.json)", ""], []
    rng, n = random.Random(f"{SEED}-sheet"), 0
    for iid, by_arm in answers().items():
        r = rows[iid]
        lines += [f"## {iid} · {r['source']}", "", f"Q: {r['question']}", "", f"Passage: \"{r['quote']}\"", ""]
        arms = sorted(by_arm); rng.shuffle(arms)
        for a in arms:
            n += 1; aid = f"A{n:03d}"; key[aid] = {"item": iid, "arm": a}
            lines += [f"**{aid}**: " + " ".join(by_arm[a].split()), ""]
            grades.append({"aid": aid, "item": iid, "grade": "", "note": ""})
    (HERE / "sheet.md").write_text("\n".join(lines))
    (HERE / "key.json").write_text(json.dumps(key, indent=1))
    g = HERE / "grades.tsv"
    if g.exists(): sys.exit("grades.tsv exists; not overwritten (delete it by hand to start grading again)")
    with g.open("w", newline="") as f:
        w = csv.DictWriter(f, ["aid", "item", "grade", "note"], delimiter="\t"); w.writeheader(); w.writerows(grades)
    print(f"{n} answers to grade in sheet.md; grades go in grades.tsv ({', '.join(f'{k} {v}' for k, v in GRADES.items())})")


def repeats(table):
    """Amendment 2: for an arm with repeat runs (<arm>, <arm>-r2, ...), supported per run, mean and range, and items
    whose grade changed between runs."""
    out, bases = [], sorted({re.sub(r"-r\d+$", "", a) for a in table if re.search(r"-r\d+$", a)})
    for base in bases:
        runs = [a for a in sorted(table) if a == base or re.fullmatch(re.escape(base) + r"-r\d+", a)]
        pct = [100 * sum(g == "S" for _, g, _ in table[a]) / len(table[a]) for a in runs]
        by_item = {}
        for a in runs:
            for i, g, _ in table[a]: by_item.setdefault(i, []).append(g)
        changed = sorted(i for i, gs in by_item.items() if len(set(gs)) > 1)
        out += ["", f"{base} over {len(runs)} runs: supported {', '.join(f'{x:.0f}%' for x in pct)}; mean {sum(pct) / len(pct):.0f}%, "
                f"range {min(pct):.0f}-{max(pct):.0f}%; grade changed between runs on {len(changed)} of {len(by_item)} items"
                + (f" ({', '.join(changed)})" if changed else "")]
    return out


def score():
    key = json.loads((HERE / "key.json").read_text())
    with (HERE / "grades.tsv").open() as f: grades = list(csv.DictReader(f, delimiter="\t"))
    missing = [g["aid"] for g in grades if g["grade"] not in GRADES]
    if missing: sys.exit(f"{len(missing)} answers not graded yet, e.g. {missing[:5]}")
    items = {r["id"]: r for r in used()}
    table = {}
    for g in grades:
        a = key[g["aid"]]["arm"]; table.setdefault(a, []).append((g["item"], g["grade"], g["note"]))
    out = ["# Belief atlas pilot: results (generated by atlas.py score)", "",
           "| model and condition | items | supported | partly | wrong | don't know | supported of answered |",
           "|---|---|---|---|---|---|---|"]
    for a in sorted(table):
        c = [x[1] for x in table[a]]; n = len(c)
        answered = n - c.count("D")
        out.append(f"| {a} | {n} | " + " | ".join(f"{c.count(k)} ({100 * c.count(k) / n:.0f}%)" for k in GRADES)
                   + (f" | {c.count('S')} of {answered} ({100 * c.count('S') / answered:.0f}%)" if answered else " | -") + " |")
    out += repeats(table)
    out += ["", "## With the passage given, not supported (item or grading problems come first)", ""]
    for a in sorted(x for x in table if x.endswith("-passage")):
        out += [f"- {a} {i}: {g} {n}".rstrip() for i, g, n in table[a] if g != "S"]
    out += ["", "## By brain, closed-book, supported of 7", "", "| brain | " + " | ".join(sorted(x for x in table if x.endswith("-closed"))) + " |",
            "|---|" + "---|" * len([x for x in table if x.endswith("-closed")])]
    for brain in BRAINS:
        cells = []
        for a in sorted(x for x in table if x.endswith("-closed")):
            cells.append(str(sum(g == "S" for i, g, _ in table[a] if items[i]["brain"] == brain)))
        out.append(f"| {brain} | " + " | ".join(cells) + " |")
    out += ["", "## Closed-book answers graded wrong (candidates for T-056)", ""]
    for a in sorted(x for x in table if x.endswith("-closed")):
        out += [f"- {a} {i} ({items[i]['card']}): {n}".rstrip() for i, g, n in table[a] if g == "W"]
    (HERE / "results.md").write_text("\n".join(out) + "\n")
    print("\n".join(out[:2 + 2 + len(table)]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__); sys.exit(0)
    cmd = a[0]
    if cmd == "pool":
        for b, c, loc, q, _ in pool(): print(f"{SHORT[b]}\t{c}\t{loc}\t{q}")
    elif cmd == "sample": sample()
    elif cmd == "check": check()
    elif cmd == "freeze": freeze()
    elif cmd == "run" and len(a) >= 3:
        rest, n = a[3:], 1
        if "--rep" in rest: k = rest.index("--rep"); n = int(rest[k + 1]); rest = rest[:k] + rest[k + 2:]
        run(a[1], a[2], set(rest) or None, n)
    elif cmd == "try" and len(a) == 4:
        r = next(x for x in used() if x["id"] == a[3]); text = prompt(r, a[2])
        print(text, "\n---\n", ollama(a[1], text)["message"]["content"])
    elif cmd == "sheet": sheet()
    elif cmd == "score": score()
    else: print(__doc__); sys.exit(2)
