#!/usr/bin/env python3
"""E-054 ground truth: one Sonnet 5.5 session per company lists the named technologies in its engineering postings
(design-e054.md). Writes sources/co/<slug>/checklist.json and checklist-log.json.  extract.py SLUG [SLUG ...]"""
import json, re, sys
from common import CO, claude, clean, total
RULE = ("Below are a company's engineering job postings. List every distinct named technology they mention, in order of first "
        "appearance, at most 30. A named technology is a programming language, framework, library, database, cloud or SaaS product, "
        "model provider, or a protocol named as a product (for example GraphQL, gRPC, WebRTC). Categories (\"a relational database\", "
        "\"distributed systems\", \"LLMs\") and practices (\"CI/CD\", \"testing\") are not items. Merge spellings of the same thing. "
        "Mark each \"required\" or \"nice\" (nice-to-have, bonus, preferred) as the posting says; if it appears as both, \"required\". "
        "Reply with JSON only: {\"items\": [{\"tech\": \"...\", \"kind\": \"required\"}]}\n\n<postings>\n")
for slug in sys.argv[1:]:
    if total() > 15: sys.exit("cost cap reached")
    d = CO / slug; p = json.loads((d / "postings.json").read_text())
    txt = "\n\n".join(f"## {t}\n{x}" for t, x in p["eng"])
    log = claude(RULE + txt + "\n</postings>", "claude-sonnet-5-5", 0.10)
    m = re.search(r"\{.*\}", log.get("result", ""), re.S)
    items = json.loads(m.group(0))["items"] if m else []
    (d / "checklist-log.json").write_text(clean(log)); (d / "checklist.json").write_text(json.dumps(items, indent=1))
    print(slug, len(items), "technologies", log.get("total_cost_usd"), flush=True)
