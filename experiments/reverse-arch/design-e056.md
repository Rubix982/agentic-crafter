# E-056 · What ten funded companies sell, their edge, and what we would need to build (T-032)

**Why.** The user moved the question from technologies to business value: what each company sells, its unique selling point, how it earns, and the high-level capabilities we would need to build to offer the same. E-055 showed public pages do not reveal a stack; they do show what is sold, so the open question is whether a capability map inferred from marketing pages matches how the company itself divides its product.

**Companies.** The ten from E-055 (pages already fetched; no new fetching except a docs index where the pack lacks one).

**Method** (inline, by the card author; no billed calls). For each company, an analysis is written from its marketing pages only (home, product, pricing, security, privacy, use cases; every page under docs, api, developers or a docs subdomain held back): what it sells, who buys, how it earns, its edge, a capability map (Mermaid) with build, buy or partner and difficulty, and what it means for a new entrant. Points not on the pages are marked *(inferred)*. Analyses stay local (`runs/business/`, gitignored; named companies).

**Check** (fixed before any analysis is written). After an analysis is saved, the company's docs are read for their top-level product sections: the API reference's sections if public, else the help centre's top-level categories, else the company is "unchecked". Coverage = share of those sections that appear as a capability in the map (same thing under any name). Map capabilities absent from the docs are listed, not counted as errors (docs cover what customers integrate with, not everything the company runs). Duffel's docs sections were seen before its analysis was written, so its check is reported but not counted.

**Prediction** (frozen with this file). Mean coverage over the checked companies, Duffel excluded, is at least 0.70: a capability map drawn from marketing pages matches how the company divides its own product. Below 0.50: marketing pages are not enough to plan what to build. Between: report which kinds of capability were missed.

**Limits.** One author writes and checks; the docs' sections are themselves a product choice, not the full system; ten companies.
