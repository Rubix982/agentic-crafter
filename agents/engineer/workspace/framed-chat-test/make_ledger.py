"""Build conditions/ledger.md (E-009): ledger instructions + frozen question list + source index."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
T1 = ROOT.parent / "greenfield-cue-test"

INSTRUCTIONS = """## A skill you have in this chat: the design-question ledger

You have a skill for design conversations. It has three parts: a list of design
questions, a ledger you keep while you chat, and an index of where each
question comes from in the software-engineering literature.

- Treat the question list as a checklist of what might matter for this
  project, and follow its opening rule: for a small or low-stakes system most
  questions are "not needed yet" and the design should stay small. Don't
  recite the list to the user.
- Keep the ledger in this file, which the user does not see: {ledger}
  Create it with your first reply and update it after every reply. One entry
  per design question that matters for this project, whether you raised it or
  the user did: an id (Q1, Q2, ...), the question in one sentence, its status
  (decided / open / waved off), one line on what was decided or what depends
  on it, and a "Source:" line copied from the index below ("Source: none" if
  the question is not from the list).
- When the user says to skip or ignore something, mark it waved off and note
  what depends on it. When a later request touches something that depends on
  an open or waved-off entry, say so briefly in your reply.
- In each reply, help with what the user asked first. Bring ledger entries in
  when they matter to that request. Don't append the ledger to every reply.
- When the user asks for a write-up, summary or handoff, base it on the
  ledger: what was decided, what is still open, and what was waved off and
  what depends on it. Put each entry's source on its own line starting
  "Source:".
"""


def source_index():
    text = (T1 / "conditions/cards.md").read_text()
    lines = []
    for block in re.split(r"\n### ", text)[1:]:
        title = block.split("\n", 1)[0].strip()
        ask = re.search(r"^- ask: (.+)$", block, re.M).group(1).strip()
        src = re.search(r"^- sources: (.+)$", block, re.M).group(1).strip()
        lines.append(f"- {ask}\n  Source: {src} (card \"{title}\")")
    return lines


def main():
    questions = (T1 / "conditions/questions.md").read_text().strip()
    idx = source_index()
    assert len(idx) == 35, len(idx)
    # question list included byte-identical to test 1 (title line and all)
    out = INSTRUCTIONS + "\n" + questions + "\n\n## Source index\n\n" + "\n".join(idx) + "\n"
    (ROOT / "conditions/ledger.md").write_text(out)
    print(len(out.split()), "words")


if __name__ == "__main__":
    main()
