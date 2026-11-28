"""E-011: assemble transcripts, strip Source: lines, shuffle into blind/<brief>/X1..X6, add Y1..Y2 (test-1 plain)."""
import json, pathlib, random, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
T1 = ROOT.parent / "greenfield-cue-test"
SRC = re.compile(r"^\s*(?:[-*>]\s*)*(?:\*\*|\*|_)?\s*sources?\s*:", re.I)


def strip_sources(text):
    lines = text.splitlines()
    kept = [l for l in lines if not SRC.match(l)]
    return "\n".join(kept), len(lines) - len(kept)


def transcript(chat, label):
    out = [f"# Conversation {label}\n"]
    stripped = 0
    for k in range(1, 6):
        user = (ROOT / "prompts" / chat / f"turn{k}.md").read_text().strip()
        if k == 1:
            user = user.split("## The user's first message", 1)[1].strip()
            brief = (T1 / "briefs" / f"{chat.split('__')[0]}.md").read_text().strip()
            assert user.startswith(brief)
            user = "(the project description, then:)\n\n" + user[len(brief):].strip()
        reply, n = strip_sources((ROOT / "runs" / chat / f"reply{k}.md").read_text().strip())
        stripped += n
        out += [f"## User message {k}\n\n{user}\n", f"## Assistant reply {k}\n\n{reply}\n"]
    return "\n".join(out), stripped


def main(brief):
    chats = [f"{brief}__c{c}__s{s}" for c in (1, 2) for s in (1, 2)]
    for c in chats:
        assert all((ROOT / "runs" / c / f"reply{k}.md").exists() for k in range(1, 6)), c
    order = chats[:]
    random.Random(f"20261127-T001-{brief}").shuffle(order)
    d = ROOT / "blind" / brief
    d.mkdir(parents=True, exist_ok=True)
    keyf = ROOT / "analysis" / "key.json"
    key = json.loads(keyf.read_text()) if keyf.exists() else {}
    key[brief] = {}
    report = {}
    for i, c in enumerate(order, 1):
        text, n = transcript(c, f"X{i}")
        (d / f"X{i}.md").write_text(text)
        key[brief][f"X{i}"] = c
        report[c] = n
    for s in (1, 2):
        (d / f"Y{s}.md").write_text(f"# Single answer Y{s}\n\n" + (T1 / "runs" / f"{brief}__c1__s{s}.md").read_text())
        key[brief][f"Y{s}"] = f"{brief}__single__s{s}"
    keyf.write_text(json.dumps(key, indent=1))
    leaks = {c: len(re.findall(r"\bledger\b|\bQ\d+\b", (d / f"X{order.index(c) + 1}.md").read_text(), re.I)) for c in chats}
    print(brief, "source lines stripped:", report, "| ledger/Q-id mentions:", leaks)


if __name__ == "__main__":
    main(sys.argv[1])
