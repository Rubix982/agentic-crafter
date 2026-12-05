#!/usr/bin/env python3
"""E-054 screen, criteria 1 and 3 (design-e054.md): for companies in sources/yc/order.json, in order, find engineering
postings (Ashby, Greenhouse, Lever public APIs, then the YC jobs page) and the site's pages for the pack. Plain curl,
one request a second. Writes sources/co/<slug>/postings.json and pages.json; appends to sources/screen.jsonl.
  python3 -I probe.py START END [ORDER-TAG, e.g. -e055]"""
import json, pathlib, re, subprocess, sys, time, html
from urllib.parse import urljoin, urlparse
HERE = pathlib.Path(__file__).resolve().parent
ENG = re.compile(r"engineer|developer|machine learning|\bML\b|\bAI\b|data|infra|security|\bSRE\b|devops|platform|architect|scientist|\bCTO\b|research|full.?stack|back.?end|front.?end", re.I)
NOT = re.compile(r"sales|account exec|marketing|recruit|designer|success|support|operations manager|\bSEO\b", re.I)
PAGE = re.compile(r"/(docs?|documentation|api|developers?|pricing|security|trust|status|subprocessors?|privacy|product|features|platform|how-it-works|solutions|integrations)(/|$|\?|#)", re.I)
SKIP = re.compile(r"/(careers?|jobs?|blog|engineering|news|press)(/|$)", re.I)

def get(url):
    time.sleep(1)
    r = subprocess.run(["curl", "-sS", "-L", "-m", "25", "-w", "\n%{http_code}", url], capture_output=True, text=True, errors="replace")
    body, _, code = r.stdout.rpartition("\n")
    return (int(code) if code.isdigit() else 0), body

def text(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", html.unescape(h or "")))).strip()

def postings(c):
    names = list(dict.fromkeys([c["slug"], re.sub(r"[^a-z0-9]", "", c["name"].lower())]))
    for n in names:
        code, b = get(f"https://api.ashbyhq.com/posting-api/job-board/{n}")
        if code == 200 and b.strip().startswith("{"):
            js = json.loads(b).get("jobs") or []
            if js: return "ashby", [(j.get("title", ""), j.get("descriptionPlain") or text(j.get("descriptionHtml"))) for j in js]
        code, b = get(f"https://boards-api.greenhouse.io/v1/boards/{n}/jobs?content=true")
        if code == 200 and b.strip().startswith("{"):
            js = json.loads(b).get("jobs") or []
            if js: return "greenhouse", [(j.get("title", ""), text(j.get("content"))) for j in js]
        code, b = get(f"https://api.lever.co/v0/postings/{n}?mode=json")
        if code == 200 and b.strip().startswith("["):
            js = json.loads(b)
            if js: return "lever", [(j.get("text", ""), " ".join([j.get("descriptionPlain") or ""] + [l.get("text", "") + ": " + text(l.get("content")) for l in j.get("lists") or []] + [j.get("additionalPlain") or ""])) for j in js]
    code, b = get(f"https://www.ycombinator.com/companies/{c['slug']}/jobs")
    m = re.search(r'data-page="([^"]+)"', b) if code == 200 else None
    if not m: return None, []
    out = []
    for j in json.loads(html.unescape(m.group(1))).get("props", {}).get("jobPostings") or []:
        if not (j.get("role") == "eng" or ENG.search(j.get("title", ""))): continue
        code, jb = get("https://www.ycombinator.com" + j["url"])
        mm = re.search(r'data-page="([^"]+)"', jb) if code == 200 else None
        if mm:
            props = json.loads(html.unescape(mm.group(1))).get("props", {})
            jp = props.get("job") or props.get("jobPosting") or {}
            desc = text(jp.get("description"))
            out.append((j.get("title", ""), desc))
    return "yc", out

def pages(site):
    if not site: return []
    code, b = get(site)
    if code != 200 or len(b) < 500: return []
    base = urlparse(site).netloc.replace("www.", "")
    found = [site]
    for href in re.findall(r'href="([^"#]+)"', b):
        u = urljoin(site, href); host = urlparse(u).netloc.replace("www.", "")
        if (host == base or host.endswith("." + base)) and PAGE.search(urlparse(u).path + "/") and not SKIP.search(urlparse(u).path) and u not in found:
            found.append(u)
    return found[:12]

start, end = int(sys.argv[1]), int(sys.argv[2])
TAG = sys.argv[3] if len(sys.argv) > 3 else ""
order = json.loads((HERE / f"sources/yc/order{TAG}.json").read_text())
for i, c in enumerate(order[start:end], start):
    src, ps = postings(c)
    eng = [(t, d) for t, d in ps if ENG.search(t) and not NOT.search(t) and len(d) > 300]
    pg = pages(c.get("website"))
    d = HERE / "sources/co" / c["slug"]; d.mkdir(parents=True, exist_ok=True)
    (d / "postings.json").write_text(json.dumps({"source": src, "eng": eng}, indent=1))
    (d / "pages.json").write_text(json.dumps(pg, indent=1))
    row = {"rank": i, "slug": c["slug"], "board": src, "eng_postings": len(eng), "eng_words": sum(len(x[1].split()) for x in eng), "pages": len(pg)}
    with open(HERE / f"sources/screen{TAG}.jsonl", "a") as f: f.write(json.dumps(row) + "\n")
    print(json.dumps(row), flush=True)
