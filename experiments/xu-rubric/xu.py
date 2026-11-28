"""E-014: Xu SDI 2E ch.10 design points as keyword tests (fixed before reading answers)."""
import json, pathlib, re, statistics as st
W = pathlib.Path(__file__).resolve().parent.parent
T1 = W / "greenfield-cue-test"
XU = {  # point (pdf page) : regex
 "X1 contact info gathering, several devices per user (p155)": r"device tokens?|contact (info|details|data)|phone numbers?.{0,40}email|several devices|multiple devices",
 "X2 third-party providers per channel (p153-157)": r"APNs|FCM|Twilio|SendGrid|\bSES\b",
 "X3 plug/unplug providers, provider unavailable (p157)": r"(swap|replace|switch|second|fallback|failover|another|add) (an? )?(SMS |email |push )?provider|provider (outage|is down|fails)|abstraction|adapter",
 "X4 no single server: horizontal scaling (p157-158)": r"single point of failure|horizontal(ly)?|scale (out|horizontally)|more workers|add workers|autoscal",
 "X5 message queues decouple components (p158)": r"\bqueues?\b|\bKafka\b|\bSQS\b|topic",
 "X6 one queue per notification type/channel (p158)": r"(per|each|one) (channel|notification type|type)[^.\n]{0,40}queue|queue (per|for each) (channel|type)|separate queues?",
 "X7 workers pull and send (p158)": r"\bworkers?\b|consumers?",
 "X8 persist notification log, never lose (p160)": r"notification log|persist|outbox|stored? (each|every) (request|notification)|write[^.\n]{0,30}before",
 "X9 dedupe by event ID; exactly-once impossible (p160)": r"dedup|idempoten|exactly[- ]once|event id",
 "X10 templates (p160-161)": r"templat",
 "X11 user settings / opt-out checked first (p161)": r"opt[- ]?out|preferences?|unsubscribe|settings",
 "X12 per-user rate limit / frequency cap (p161)": r"frequency cap|rate[- ]limit|cap (on|per)|per[- ]user limit|no more than \d+|at most \d+ (push|notifications|messages)",
 "X13 retry with limit (p161)": r"\bretr(y|ies|ied)\b|backoff",
 "X14 authenticate senders (appKey/appSecret) (p161)": r"authenticat|\bauth\b|mTLS|API key|credential|only (authorised|authorized|internal)",
 "X15 monitor queued notifications (p161)": r"queue (depth|length|lag|age)|consumer lag|backlog|monitor",
 "X16 events tracking: open/click/delivery (p162)": r"open rate|click|delivered|delivery (status|receipt|tracking)|track(ing)?|analytics",
}
key = json.loads((T1 / "analysis/key.json").read_text())["b6-notify"]
res = {}
for x, run in sorted(key.items(), key=lambda kv: kv[1]):
    t = (T1 / "runs" / f"{run}.md").read_text()
    res[run] = {p: bool(re.search(rx, t, re.I)) for p, rx in XU.items()}
for c in ("c1", "c2", "c3"):
    v = [sum(r.values()) / len(XU) for k, r in res.items() if f"__{c}__" in k]
    print(c, "coverage", [round(a, 2) for a in v], "mean", round(st.mean(v), 3))
print("\nmissed points (run: points):")
for k, r in res.items():
    miss = [p.split(" ")[0] for p, ok in r.items() if not ok]
    print(" ", k.split("__", 1)[1], miss)
json.dump(res, open(pathlib.Path(__file__).parent / "coverage.json", "w"), indent=1)
