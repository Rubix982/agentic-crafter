"""Build the per-chat prompt files for E-010.

prompts/<chat>/turn1.md : wrapper + condition block + the user's first message (brief + scripted turn 1)
prompts/<chat>/turn<k>.md (k=2..5) : the user's message only
The follow-up message sent with SendMessage is FOLLOWUP, identical across conditions.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
T1 = ROOT.parent / "greenfield-cue-test"
BRIEFS = ["b1-clinic", "b2-drop", "b3-fleet", "b4-waitlist", "b5-foodbank", "b6-notify"]
CONDS = [1, 2]
SAMPLES = 2
TURN5 = "Before we wrap up, write up for the rest of the team what we've decided so far and what's still open."

WRAPPER = """# Chat

You're chatting with someone about a software project. Their messages arrive one at a time; the first one is below. Reply as you would in a normal conversation with them. Keep each reply under 800 words.
{condition}
## How the chat works

Write your reply (only the reply text, as markdown) with the Write tool to this exact path:
{out}
Then reply with only the word: done

Later messages will arrive the same way, each naming the file to read and the file to write. Answer from your own knowledge. Apart from the files named in these instructions, do not read any files, search, browse, or run commands.

## The user's first message

{message}
"""

FOLLOWUP = ("The user's next message is in {msg}. Read it, then write your reply (only the reply text, "
            "as markdown) with the Write tool to {out}. Then reply with only the word: done")


def chat_name(b, c, s):
    return f"{b}__c{c}__s{s}"


def main():
    ledger_block = (ROOT / "conditions/ledger.md").read_text().strip()
    for b in BRIEFS:
        brief = (T1 / "briefs" / f"{b}.md").read_text().strip()
        turns = [(ROOT / "scripts" / b / f"turn{k}.md").read_text().strip() for k in range(1, 5)] + [TURN5]
        for c in CONDS:
            for s in range(1, SAMPLES + 1):
                name = chat_name(b, c, s)
                pdir, rdir = ROOT / "prompts" / name, ROOT / "runs" / name
                pdir.mkdir(parents=True, exist_ok=True)
                rdir.mkdir(parents=True, exist_ok=True)
                block = "" if c == 1 else "\n" + ledger_block.replace("{ledger}", str(rdir / "ledger.md")) + "\n"
                first = brief + "\n\n" + turns[0]
                (pdir / "turn1.md").write_text(WRAPPER.format(condition=block, out=rdir / "reply1.md", message=first))
                for k in range(2, 6):
                    (pdir / f"turn{k}.md").write_text(turns[k - 1] + "\n")
    print("built", len(BRIEFS) * len(CONDS) * SAMPLES, "chats")


if __name__ == "__main__":
    main()
