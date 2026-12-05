"""E-054 shared helpers: the claude -p call, paths, the template answer, the cost total."""
import json, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CO = HERE / "sources" / "co"
BRAIN = ROOT / "system-design-brain"
T2 = ("Web and mobile clients reach a CDN, then a load balancer or API gateway, then a monolith or a few services (REST or GraphQL) "
      "running in containers on Kubernetes or ECS in AWS. PostgreSQL is the main database, Redis the cache, S3 the object store. "
      "A job queue (SQS, Sidekiq or Celery) feeds background workers. Authentication through Auth0, Cognito or an in-house OAuth service. "
      "Billing through Stripe. Email through SendGrid. Search on Elasticsearch or OpenSearch. Product analytics into a warehouse "
      "(Snowflake or BigQuery) through an ETL tool. AI features call OpenAI or Anthropic APIs. Monitoring in Datadog. CI/CD on GitHub "
      "Actions; infrastructure in Terraform. The front end is React with TypeScript (Next.js); the back end is Python (FastAPI) or "
      "Node.js with TypeScript.")

def selected():
    return json.loads((HERE / "sources" / "selected.json").read_text())

def claude(prompt, model, budget, extra=(), timeout=1500):
    prompt = prompt.replace("\x00", "")  # E-055: a fetched page held null bytes, which cannot pass as an argument
    cmd = ["claude", "-p", prompt, "--bare", "--disable-slash-commands", "--model", model, "--output-format", "json",
           "--max-budget-usd", str(budget), "--no-session-persistence", *extra]
    with tempfile.TemporaryDirectory(prefix="ra-") as ws:
        r = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=timeout)
    try: log = json.loads(r.stdout)
    except json.JSONDecodeError: log = {"error": "no json", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
    return log

def clean(log):
    return json.dumps(log, indent=1).replace(str(ROOT), "<repo>").replace(str(pathlib.Path.home()), "~")

def total():
    t = 0.0
    for f in list((HERE / "runs").glob("**/*.json")) + list(CO.glob("*/checklist-log.json")):
        try: d = json.loads(f.read_text())
        except Exception: continue
        t += d.get("total_cost_usd") or 0
    return t

def capped(eng, cap=15000):
    """Engineering postings as text, first `cap` words in board order, cut at a posting boundary when one fits (E-055 deviation)."""
    out, n = [], 0
    for t, x in eng:
        w = len(x.split())
        if n + w > cap:
            if not out: out.append(f"## {t}\n" + " ".join(x.split()[:cap]))
            break
        out.append(f"## {t}\n{x}"); n += w
    return "\n\n".join(out)
