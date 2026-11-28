"""Compact driver: `ready.py` lists chats whose last sent turn is answered; `ready.py mark k chat...` records sends."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parent
A = json.loads((R / "analysis/agents.json").read_text())
SP = R / "analysis/sent.json"
S = json.loads(SP.read_text()) if SP.exists() else {}
if len(sys.argv) > 2 and sys.argv[1] == "mark":
    for c in sys.argv[3:]:
        S[c] = int(sys.argv[2])
    SP.write_text(json.dumps(S, indent=1)); sys.exit()
fin = 0
for c, a in sorted(A.items()):
    got = len(list((R / "runs" / c).glob("reply*.md")))
    s = S.get(c, 1)
    if got >= 5: fin += 1
    elif got >= s: print(a, c, s + 1)
print("finished", fin, "of", len(A))
