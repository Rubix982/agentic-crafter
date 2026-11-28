"""Turn-by-turn driver bookkeeping for E-010.

  python3 chatctl.py reg <chat> <agentId>   record which agent runs a chat
  python3 chatctl.py next <agentId|chat>     print the next message to send, or FINISHED / WAITING
  python3 chatctl.py status                  one line per chat: replies written
"""
import json, pathlib, sys
from build_chats import FOLLOWUP

ROOT = pathlib.Path(__file__).resolve().parent
TRACK = ROOT / "analysis" / "agents.json"


def load():
    return json.loads(TRACK.read_text()) if TRACK.exists() else {}


def replies(chat):
    d = ROOT / "runs" / chat
    return sorted(int(p.stem[5:]) for p in d.glob("reply*.md"))


def main():
    cmd = sys.argv[1]
    t = load()
    if cmd == "reg":
        t[sys.argv[2]] = sys.argv[3]
        TRACK.write_text(json.dumps(t, indent=1))
        print("registered", sys.argv[2])
    elif cmd == "next":
        key = sys.argv[2]
        chat = key if key in t else next((c for c, a in t.items() if a == key), None)
        if chat is None:
            print("UNKNOWN"); return
        r = replies(chat)
        k = (max(r) if r else 0) + 1
        if r != list(range(1, k)):
            print(f"GAP {chat} {r}"); return
        if k > 5:
            print(f"FINISHED {chat}"); return
        if k == 1:
            print(f"WAITING {chat} (no reply1 yet)"); return
        print(f"{chat} -> turn {k}\nTO {t[chat]}\n" + FOLLOWUP.format(msg=ROOT / "prompts" / chat / f"turn{k}.md", out=ROOT / "runs" / chat / f"reply{k}.md"))
    elif cmd == "status":
        done = 0
        for chat in sorted(p.name for p in (ROOT / "runs").iterdir()):
            r = replies(chat)
            done += len(r) == 5
            print(f"{chat:28} {'reg' if chat in t else '   '} {r}")
        print("finished chats:", done)


if __name__ == "__main__":
    main()
