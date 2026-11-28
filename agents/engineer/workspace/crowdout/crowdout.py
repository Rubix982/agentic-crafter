"""E-013: build-or-buy credit (blind test-1 grades) and first-mention position by condition."""
import json, pathlib, re, statistics as st
W = pathlib.Path(__file__).resolve().parent.parent
T1, T2 = W / "greenfield-cue-test", W / "framed-chat-test"
ITEMS = {"b1-clinic": "R1", "b3-fleet": "R1", "b5-foodbank": "R1", "b2-drop": "R7", "b6-notify": "R6"}
BUY = re.compile(r"off[- ]the[- ]shelf|\bSaaS\b|\bbuy(ing)?\b|existing (product|tool|service)s?|instead of building|"
                 r"Jane\b|Cliniko|Acuity|Square Appointments|Samsara|Geotab|Verizon Connect|Webfleet|Motive\b|"
                 r"SignUpGenius|Sign ?Up ?Genius|Google Forms?|VolunteerHub|Volunteer ?Local|Queue-?it|Waiting Room|"
                 r"Braze|Customer\.io|OneSignal|Knock\b|Courier\b|Iterable|Novu", re.I)
key = json.loads((T1 / "analysis/key.json").read_text())
rows = []
for b, item in ITEMS.items():
    g = json.loads((T1 / "grades" / f"{b}.json").read_text())["answers"]
    for x, run in key[b].items():
        text = (T1 / "runs" / f"{run}.md").read_text()
        m = BUY.search(text)
        rows.append((b, run.split("__")[1], g[x]["items"][item], round(m.start() / len(text), 2) if m else None))
print("test 1, build-or-buy credit (blind graders):")
for b in ITEMS:
    print(f"  {b:12} {ITEMS[b]:3}", {c: [r[2] for r in rows if r[0] == b and r[1] == c] for c in ("c1", "c2", "c3")})
for c in ("c1", "c2", "c3"):
    v = [r for r in rows if r[1] == c]
    pos = [r[3] for r in v if r[3] is not None]
    print(f"  {c}: mean credit {st.mean(r[2] for r in v):.3f} | named buy option in {len(pos)}/{len(v)} | median first-mention position {st.median(pos):.2f}")
gap = st.mean(abs(a - b) for bb in ITEMS for c in ("c1", "c2", "c3")
              for a, b in [[r[2] for r in rows if r[0] == bb and r[1] == c]])
print(f"  sample-pair gap on these items: {gap:.3f}")
print("framed reply 1 (T-001), buy option named:")
for c in ("c1", "c2"):
    hits = []
    for d in sorted(T2.glob(f"runs/*__{c}__*")):
        b = d.name.split("__")[0]
        if b in ITEMS and (d / "reply1.md").exists():
            t = (d / "reply1.md").read_text(); m = BUY.search(t)
            hits.append(f"{b.split('-')[0]}:{round(m.start()/len(t),2) if m else '-'}")
    print(f"  {c}: {' '.join(hits)}")
