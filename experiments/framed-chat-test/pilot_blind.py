"""Pilot: shuffle every reply1 per brief into pilot/<brief>.md as P1..Pn; mask Source lines and ledger words."""
import json, pathlib, random, re
R = pathlib.Path(__file__).resolve().parent
T1 = R.parent / "greenfield-cue-test"
SRC = re.compile(r"^\s*(?:[-*>]\s*)*(?:\*\*|\*|_)?\s*sources?\s*:", re.I)
key = {}
for b in ["b1-clinic", "b2-drop", "b3-fleet", "b4-waitlist", "b5-foodbank", "b6-notify"]:
    chats = sorted(p.parent.name for p in R.glob(f"runs/{b}__*/reply1.md"))
    random.Random(f"pilot-{b}").shuffle(chats)
    rub = json.loads((T1 / "rubrics" / f"{b}.json").read_text())
    pre = json.loads((R / "prereg" / f"{b}.json").read_text())
    out = [f"# {b}", "## Critical items"]
    out += [f"- {i['id']}: {i['consideration']} FULL: {i['full_credit']}" for i in rub["items"] if i["weight"] == "critical"]
    out += ["## Turn-1 pairs"] + [f"- {p['key']}: {p['test']}" for p in pre["pairs"] if p["turn"] == 1]
    out += ["## User turn 1", (R / "scripts" / b / "turn1.md").read_text().strip()]
    key[b] = {}
    for i, c in enumerate(chats, 1):
        t = "\n".join(l for l in (R / "runs" / c / "reply1.md").read_text().splitlines() if not SRC.match(l))
        t = re.sub(r"\bledger\b", "[notes]", t, flags=re.I)
        t = re.sub(r"\bQ\d+\b", "[n]", t)
        out += [f"## P{i}", t.strip()]
        key[b][f"P{i}"] = c
    (R / "pilot" / f"{b}.md").write_text("\n\n".join(out) + "\n")
(R / "pilot" / "key.json").write_text(json.dumps(key, indent=1))
print({b: len(v) for b, v in key.items()})
