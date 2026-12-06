#!/usr/bin/env python3
"""System-design brain: look up design cards drawn from 13 architecture books and public web sources.

  lookup.py index                  one line per card: id | ask
  lookup.py search TEXT...         top 20 cards, BM25-ranked; pass the whole design point
  lookup.py show ID [ID...]        ask, branches, skip-when, story, source and recorded check of each card
  lookup.py page BOOK PAGE         text of the cited page from the PDF (needs pdftotext); without the
                                   book, the recorded checks for that page
  lookup.py page DOC [PAGE|WORDS]  a web source's saved copy (the [doc ...] key in a card's source line)
  lookup.py fetch DOC [--force]    download a web source from its original URL into sources/, then say
                                   whether each citing card's quote is still on today's copy (T-011)

BOOK is the id prefix: ddia ddd cleanarch releaseit sre bsrs sdi goos pragprog
accelerate mmm microservices ir. PAGE is the page number exactly as the card cites it.
DOC is aws-isolation, aws-fundamentals, local-first, dora-2024, aws-genai-lens, ir-joachims-2005, ir-thomas-2024, gpu-mooncake, gpu-orca or gpu-vllm (give PAGE), or azure-tenancy-models,
azure-tenant-lifecycle, azure-updates, azure-noisy-neighbor, bl-<article>, llm-owasp-NN, llm-anthropic-agents, owasp-cs-<sheet>, sec-wiz-moltbook, sec-nvd-lovable, aip-NNN, applied-llms, genai-platform, azure-ai-*, gpu-deepseek, prov-openai-*, prov-anthropic-* (give words from the
section heading, or nothing for the whole page). Each card file header gives its web copies' fetch dates.
"""
import os, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
BOOKS_DIR = pathlib.Path(os.environ.get("SD_BOOKS_DIR", pathlib.Path.home() / "code" / "books"))
# PDF file and offset (pdf page = cited page + offset); offsets verified in [R-003]
BOOKS = {
    "ddd": ("Domain Driven Design - Eric Evans.pdf", 0),
    "ddia": ("Databases/Designing Data Intensive Applications.pdf", 22),
    "cleanarch": ("Software Engineering/Clean Architecture - Robert C Martin.pdf", 0),
    "releaseit": ("Software Project Management/Release It! Design and Deploy Production-Ready Software.pdf", 0),
    "sre": ("Site Reliability Engineering/The Site Reliability Workbook.pdf", 32),
    "bsrs": ("Security/Building Secure And Reliable Systems - Heather Adkins, Betsy Beyer, Paul Blankinship.pdf", 36),
    "sdi": ("Interviews/System Design Interview - An Insider's Guide, 2E.pdf", 0),
    "goos": ("Growing Object Oriented Software Guided by Tests.pdf", 25),
    "pragprog": ("Software Engineering/The Pragmatic Programmer - Andrew Hunt.pdf", 25),
    "accelerate": ("Software Engineering/The Science Of Lean Software And DevOps, Accelerate - Building And Scaling High Performing Technology Organizations.pdf", 0),
    "mmm": ("Software Project Management/The Mythical Man Month - Essays on Software Engineering, Anniversary Edition 2E, Brooks 1974.pdf", 14),
    "microservices": ("System Design/Advanced Microservices - A Hands-on Approach to Microservice Infrastructure & Tooling.pdf", [(1, 15), (13, 14), (90, 13), (158, 12)]),  # offset steps down: blank pages missing from the PDF (E-018 era, R-018)
    "ir": ("Information Retrieval/Introduction To Information Retrieval.pdf", 37),
    "hpm": ("Databases/High Performance MySQL: Optimization, Backups, and Replication.pdf", 30),  # 3rd ed. (2012), R-046
    "sqlc": ("Databases/SQL Cookbook: Query Solutions and Techniques for Database Developers 2E.pdf", 23),  # 2nd ed. (2020), R-046
    "fds": ("Databases/Fundamentals of Database Systems 7E.pdf", 31),  # Elmasri & Navathe, 7th ed. (2016), R-092
    "sommerville": ("Software Engineering/Software Engineering - Ian Sommerville, 9E.pdf", 17),  # 9th ed. (2011); printed p. 87 = pdf p. 104 (R-157)
    "aima": ("Artificial Intelligence/Aritificial Intelligence, A  Modern Approach 3E.pdf", 19),  # Russell & Norvig, 3rd ed. (2010), R-095
    "tps": ("Software Project Management/Toyota Production System Beyond Large-Scale Production.pdf", 0),  # no printed page numbers; cited by PDF page (R-047)
    "phoenix": ("Software Project Management/The Phoenix Project - A Novel about IT, DevOps, and Helping Your Business Win.pdf", 1),
    "aad": ("Software Project Management/The Art Of Agile Development - James Shore.pdf", 28),  # 1st ed. (2007)
    "tia": ("DevOps/Terraform In Action.pdf", 28),  # Winkler 2021 (R-048)
    "dd": ("DevOps/Docker Deep Dive Zero To Docker In A Single Book May 2020nbsped.pdf", 0),  # no printed page numbers
    "ha": ("DevOps/Load Balancing With Haproxy By Nick Ramirez (z Lib.org).pdf", 0),  # no printed page numbers
    "kur": ("DevOps/Kubernetes Up Running - Dive Into The Future Of Infrastructure, 2E, Brendan Burns.pdf", 20),  # 2nd ed. (2019), R-050
    "geron": ("Artificial Intelligence/Aurélien Géron - Hands-On Machine Learning with Scikit-Learn, Keras, and Tensorflow_ Concepts, Tools, and Techniques to Build Intelligent Systems-(2019).pdf", 26),  # 2nd ed. (2019), R-051  # Manning, Raghavan & Schütze, online edition 2009; ch. 8 only (R-030)
    "kurose": ("Computer Networking/Computer Networking - A Top Down Approach, 7E.pdf", 0),  # 7th ed. (2017); no printed page numbers (R-052)
    "pcs": ("DevOps/Practical Cloud Security.pdf", 10),  # Dotson 2019; local copy is a 90-page excerpt (R-054)
    "podeswa": ("Agile/The Agile Guide to Business Analysis & Planning, From Strategic Plan to Detailed Requirements - Addison Wesley Professional, Howard Podeswa.pdf", 0),  # 2021; partial local copy, no printed page numbers (R-055)
}


# Web sources saved in sources/ (fetch dates in each card file header): file and offset (None = no pages)
WEB = {
    "aws-isolation": ("aws-isolation.pdf", 5),        # SaaS Tenant Isolation Strategies, Aug 2020
    "aws-fundamentals": ("aws-fundamentals.pdf", 4),  # SaaS Architecture Fundamentals, Aug 2022
    "azure-tenancy-models": ("azure-tenancy-models.txt", None),
    "azure-tenant-lifecycle": ("azure-tenant-lifecycle.txt", None),
    "azure-updates": ("azure-updates.txt", None),
    "azure-noisy-neighbor": ("azure-noisy-neighbor.txt", None),
    "local-first": ("local-first.pdf", -153),         # Kleppmann et al., Onward! 2019, pp. 154-178
    # AWS Builders' Library articles (2019-2021), saved as text
    "bl-fallback": ("bl-fallback.txt", None),
    "bl-static-stability": ("bl-static-stability.txt", None),
    "bl-shuffle-sharding": ("bl-shuffle-sharding.txt", None),
    "bl-caching": ("bl-caching.txt", None),
    "bl-queue-backlogs": ("bl-queue-backlogs.txt", None),
    "bl-rollback-safety": ("bl-rollback-safety.txt", None),
    "bl-fairness": ("bl-fairness.txt", None),
    "bl-constant-work": ("bl-constant-work.txt", None),
    # OWASP Top 10 for LLM Applications 2025 entries; Anthropic "Building effective agents" (Dec 2024)
    "llm-owasp-01": ("llm-owasp-01.txt", None),
    "llm-owasp-02": ("llm-owasp-02.txt", None),
    "llm-owasp-05": ("llm-owasp-05.txt", None),
    "llm-owasp-06": ("llm-owasp-06.txt", None),
    "llm-owasp-07": ("llm-owasp-07.txt", None),
    "llm-owasp-08": ("llm-owasp-08.txt", None),
    "llm-owasp-10": ("llm-owasp-10.txt", None),
    "llm-anthropic-agents": ("llm-anthropic-agents.txt", None),
    # OWASP Cheat Sheet Series (markdown), Wiz on Moltbook (Feb 2026), NVD CVE-2025-48757: web-app security checklist (R-045)
    "owasp-cs-authorization": ("owasp-cs-authorization.txt", None),
    "owasp-cs-idor": ("owasp-cs-idor.txt", None),
    "owasp-cs-secrets": ("owasp-cs-secrets.txt", None),
    "owasp-cs-passwords": ("owasp-cs-passwords.txt", None),
    "owasp-cs-authentication": ("owasp-cs-authentication.txt", None),
    "owasp-cs-session": ("owasp-cs-session.txt", None),
    "owasp-cs-sqli": ("owasp-cs-sqli.txt", None),
    "owasp-cs-xss": ("owasp-cs-xss.txt", None),
    "owasp-cs-upload": ("owasp-cs-upload.txt", None),
    "sec-wiz-moltbook": ("sec-wiz-moltbook.txt", None),
    "sec-nvd-lovable": ("sec-nvd-lovable.txt", None),
    "gh-secure-use": ("gh-secure-use.txt", None),  # GitHub Docs, secure use of Actions (R-050)
    "stripe-webhooks": ("stripe-webhooks.txt", None),  # Stripe Docs (R-056)
    "stripe-idempotency": ("stripe-idempotency.txt", None),
    "stripe-connect-accounts": ("stripe-connect-accounts.txt", None),        # Stripe Docs, Connected account types (legacy) (R-190)
    "stripe-destination-charges": ("stripe-destination-charges.txt", None),  # Stripe Docs, Create destination charges (R-190)
    "fowler-feature-toggles": ("fowler-feature-toggles.txt", None),  # Hodgson, "Feature Toggles (aka Feature Flags)", martinfowler.com (R-193)
    "github-scientist": ("github-scientist.txt", None),  # GitHub Blog, "Move Fast and Fix Things" (2015) (R-193)
    "stripe-online-migrations": ("stripe-online-migrations.txt", None),  # Stripe Blog, "Online migrations at scale" (2017) (R-193)
    "stripe-direct-charges": ("stripe-direct-charges.txt", None),            # Stripe Docs, Create direct charges (R-190)
    "ecfr-64-1200": ("ecfr-64-1200.txt", None),                              # 47 CFR 64.1200, eCFR current to 2026-11-30 (R-190)
    "fcc-24-17": ("fcc-24-17.txt", None),                                    # FCC Declaratory Ruling FCC 24-17, AI voices (R-190)
    "deps-hallucination": ("deps-hallucination.txt", None),  # Spracklen et al., package hallucinations (R-058)
    "deps-cox": ("deps-cox.txt", None),  # Russ Cox, Our Software Dependency Problem (2019)
    "deps-npm-ci": ("deps-npm-ci.txt", None),  # npm docs, npm ci
    "deps-pip-secure": ("deps-pip-secure.txt", None),  # pip docs, Secure installs
    "deps-nvd-xz": ("deps-nvd-xz.txt", None),  # NVD, CVE-2024-3094 (xz)
    "http-rfc9111": ("http-rfc9111.txt", None),  # RFC 9111, HTTP Caching (R-059)
    "http-mdn-caching": ("http-mdn-caching.txt", None),  # MDN, HTTP caching guide
    "http-steam-2015": ("http-steam-2015.txt", None),  # Valve, "Update on Christmas Issues" (Steam, December 2015)
    "tls-cabf-sc081": ("tls-cabf-sc081.txt", None),  # CA/Browser Forum ballot SC-081v3 (R-060)
    "tls-le-45": ("tls-le-45.txt", None),  # Let's Encrypt, Decreasing Certificate Lifetimes to 45 Days (2025-12-02)
    "tls-le-64": ("tls-le-64.txt", None),  # Let's Encrypt, 64-Day Certificate Lifetimes Coming Feb 2027 (2026-10-07)
    "tls-le-email": ("tls-le-email.txt", None),  # Let's Encrypt, Expiration Notification Service Has Ended (2025-06-26)
    "tls-mdn-hsts": ("tls-mdn-hsts.txt", None),  # MDN, Strict-Transport-Security
    "tls-hsts-preload": ("tls-hsts-preload.txt", None),  # hstspreload.org
    "cost-gcp-budgets": ("cost-gcp-budgets.txt", None),  # Google Cloud Billing, budgets and budget alerts (R-061)
    "cost-gcp-disable": ("cost-gcp-disable.txt", None),  # Google Cloud Billing, disable billing with notifications
    "cost-gcp-spendcap": ("cost-gcp-spendcap.txt", None),  # Google Cloud Billing, manage a spend cap budget
    "cost-aws-budgets": ("cost-aws-budgets.txt", None),  # AWS Cost Management, managing costs with AWS Budgets
    "cost-aws-actions": ("cost-aws-actions.txt", None),  # AWS Cost Management, configuring budget actions
    "cost-aws-block-bedrock": ("cost-aws-block-bedrock.txt", None),  # AWS Cost Management, blocking Bedrock usage with an AI budget
    "privacy-gdpr-transfers": ("privacy-gdpr-transfers.txt", None),  # GDPR Arts 44, 45, 46, 49 as adopted, legislation.gov.uk (R-172)
    "privacy-ec-adequacy": ("privacy-ec-adequacy.txt", None),  # European Commission, Adequacy decisions page (R-172)
    "privacy-gdpr": ("privacy-gdpr.txt", None),  # GDPR Arts 3, 12, 27, 28, 33, 34, 83 as adopted, via legislation.gov.uk (R-062)
    "aiact-text": ("aiact-text.txt", None),  # AI Act Arts 50, 99, 111, 113 as amended, via artificialintelligenceact.eu (R-063)
    "aiact-ec": ("aiact-ec.txt", None),  # European Commission, AI Act policy page (timeline, AI Omnibus)
    "websec-nist-63b": ("websec-nist-63b.txt", None),  # NIST SP 800-63B-4, authentication and authenticator management (R-064)
    "pay-stripe-pci-guide": ("pay-stripe-pci-guide.txt", None),  # Stripe, "A guide to PCI compliance" (R-065)
    "pay-pcissc-saqa-2025": ("pay-pcissc-saqa-2025.txt", None),  # PCI SSC blog, SAQ A updates (30 Jan 2025)
    "pay-stripe-security-guide": ("pay-stripe-security-guide.txt", None),  # Stripe docs, Integration security guide
    "flags-hodgson": ("flags-hodgson.txt", None),  # Pete Hodgson, Feature Toggles (aka Feature Flags), martinfowler.com 2017 (R-068)
    "flags-wiki-knight": ("flags-wiki-knight.txt", None),  # Wikipedia, Knight Capital Group (2012 trading loss; cites the SEC order)
    "appstore-apple-guidelines": ("appstore-apple-guidelines.txt", None),  # Apple, App Store Review Guidelines (last updated 16 Oct 2026) (R-070)
    "appstore-gplay-deletion": ("appstore-gplay-deletion.txt", None),  # Google Play Console Help, app account deletion requirements
    "migrate-sato": ("migrate-sato.txt", None),  # Danilo Sato, Parallel Change, martinfowler.com bliki 2014 (R-072)
    "migrate-stripe": ("migrate-stripe.txt", None),  # Stripe engineering blog, Online migrations at scale (Jacqueline Xu, 2017)
    "cron-k8s-cronjob": ("cron-k8s-cronjob.txt", None),  # Kubernetes docs, CronJob concept page (R-074)
    "cron-gha-schedule": ("cron-gha-schedule.txt", None),  # GitHub Docs, Events that trigger workflows (schedule)
    "time-w3c": ("time-w3c.txt", None),  # W3C, Working with Time and Timezones (Group Note Draft, 20 Nov 2026) (R-075)
    "time-skeet": ("time-skeet.txt", None),  # Jon Skeet, Storing UTC is not a silver bullet (2019)
    "webhooks-standard": ("webhooks-standard.txt", None),  # Standard Webhooks specification (markdown, GitHub) (R-076)
    "webhooks-owasp-ssrf": ("webhooks-owasp-ssrf.txt", None),  # OWASP Server-Side Request Forgery Prevention Cheat Sheet (markdown)
    "robots-intro": ("robots-intro.txt", None),  # Google Search Central, Introduction to robots.txt (R-077)
    "robots-noindex": ("robots-noindex.txt", None),  # Google Search Central, Block Search indexing with noindex
    "robots-google-extended": ("robots-google-extended.txt", None),  # Google crawling docs, Overview of the Google-Extended token
    "cookies-edpb-taskforce": ("cookies-edpb-taskforce.txt", None),  # EDPB, Report of the Cookie Banner Taskforce (17 Jan 2023) (R-079)
    "cookies-edpb-guidelines": ("cookies-edpb-guidelines.txt", None),  # EDPB Guidelines 2/2023 on technical scope of Art. 5(3) ePrivacy, v2.0 (7 Oct 2024)
    "cookies-uk-sch12": ("cookies-uk-sch12.txt", None),  # UK Data (Use and Access) Act 2025, Schedule 12 (PECR Schedule A1), in force 5 Feb 2026
    "websec-owasp-logging": ("websec-owasp-logging.txt", None),  # OWASP Logging Cheat Sheet (markdown) (R-080)
    "search-pg-textsearch-intro": ("search-pg-textsearch-intro.txt", None),  # PostgreSQL docs, textsearch-intro (R-082)
    "search-pg-textsearch-controls": ("search-pg-textsearch-controls.txt", None),  # PostgreSQL docs, textsearch-controls (R-082)
    "search-pg-textsearch-indexes": ("search-pg-textsearch-indexes.txt", None),  # PostgreSQL docs, textsearch-indexes (R-082)
    "search-pg-textsearch-tables": ("search-pg-textsearch-tables.txt", None),  # PostgreSQL docs, textsearch-tables (R-082)
    "search-pg-pgtrgm": ("search-pg-pgtrgm.txt", None),  # PostgreSQL docs, pgtrgm (R-082)
    "agents-metr-reward-hacking": ("agents-metr-reward-hacking.txt", None),  # METR, Recent Frontier Models Are Reward Hacking (5 Jun 2025) (R-095)
    "twelve-factor": ("twelve-factor.txt", None),  # The Twelve-Factor App, config/backing services/parity/disposability/logs (R-099)
    "cors-mdn": ("cors-mdn.txt", None),  # MDN, Cross-Origin Resource Sharing (CORS) guide (R-100)
    "cors-owasp-html5": ("cors-owasp-html5.txt", None),  # OWASP HTML5 Security Cheat Sheet (markdown)
    "csrf-owasp": ("csrf-owasp.txt", None),  # OWASP Cross-Site Request Forgery Prevention Cheat Sheet (markdown) (R-101)
    "csp-owasp": ("csp-owasp.txt", None),  # OWASP Content Security Policy Cheat Sheet (markdown) (R-102)
    "massassign-owasp": ("massassign-owasp.txt", None),  # OWASP Mass Assignment Cheat Sheet (markdown) (R-103)
    "massassign-owasp-api3": ("massassign-owasp-api3.txt", None),  # OWASP API Security Top 10 2023, API3 (markdown)
    "redirect-owasp": ("redirect-owasp.txt", None),  # OWASP Unvalidated Redirects and Forwards Cheat Sheet (markdown) (R-105)
    "errors-owasp": ("errors-owasp.txt", None),  # OWASP Error Handling Cheat Sheet (markdown) (R-106)
    "docker-owasp": ("docker-owasp.txt", None),  # OWASP Docker Security Cheat Sheet (markdown) (R-107)
    "thirdjs-owasp": ("thirdjs-owasp.txt", None),  # OWASP Third Party JavaScript Management Cheat Sheet (markdown) (R-108)
    "jwt-rfc8725": ("jwt-rfc8725.txt", None),  # IETF RFC 8725, JSON Web Token Best Current Practices (R-109)
    "graphql-owasp": ("graphql-owasp.txt", None),  # OWASP GraphQL Cheat Sheet (markdown) (R-111)
    "graphql-org": ("graphql-org-security.txt", None),  # graphql.org, Learn: Security (MDX source) (R-111)
    "graphql-detectify": ("graphql-detectify.txt", None),  # Detectify Labs, Bottarini, New Relic GraphQL licence key (14 March 2018) (R-111)
    "asvs-front": ("asvs-front.txt", None),  # OWASP ASVS 5.0.0 frontispiece (May 2025) (R-113)
    "asvs-what": ("asvs-what.txt", None),  # OWASP ASVS 5.0.0, "What is the ASVS?" (R-113)
    "asvs-cert": ("asvs-cert.txt", None),  # OWASP ASVS 5.0.0, "Assessment and Certification" (R-113)
    "asvs-v4": ("asvs-v4.txt", None),  # OWASP ASVS 5.0.0, "Changes Compared to v4.x" (R-113)
    "stories-patton": ("stories-patton.txt", None),  # Jeff Patton, "The New User Story Backlog is a Map" (8 October 2008) (R-114)
    "stories-wake": ("stories-wake.txt", None),  # Bill Wake, "INVEST in Good Stories, and SMART Tasks" (17 August 2003) (R-114)
    "stories-lawrence": ("stories-lawrence.txt", None),  # Humanizing Work (Lawrence, Green), "Guide to Splitting User Stories" (R-114)
    "net-cisa-aa23-278a": ("net-cisa-aa23-278a.txt", None),  # NSA and CISA, Top Ten Cybersecurity Misconfigurations, AA23-278A (5 October 2023) (R-115)
    "net-aws-vpc-practices": ("net-aws-vpc-practices.txt", None),  # AWS VPC User Guide, Security best practices for your VPC (R-115)
    "net-aws-private-nat": ("net-aws-private-nat.txt", None),  # AWS VPC User Guide, Example: VPC with servers in private subnets and NAT (R-115)
    "net-aws-rds-scenarios": ("net-aws-rds-scenarios.txt", None),  # AWS RDS User Guide, Scenarios for accessing a DB instance in a VPC (R-115)
    "net-aws-rds-vpc": ("net-aws-rds-vpc.txt", None),  # AWS RDS User Guide, Working with a DB instance in a VPC (R-115)
    "webhooks-github-bp": ("webhooks-github-bp.txt", None),  # GitHub Docs, Best practices for using webhooks (R-120)
    "webhooks-github-validate": ("webhooks-github-validate.txt", None),  # GitHub Docs, Validating webhook deliveries (R-120)
    "webhooks-github-failed": ("webhooks-github-failed.txt", None),  # GitHub Docs, Handling failed webhook deliveries (R-120)
    "oauth-rfc9700": ("oauth-rfc9700.txt", None),  # IETF RFC 9700, Best Current Practice for OAuth 2.0 Security (BCP 240, January 2025) (R-121)
    "reset-owasp": ("reset-owasp.txt", None),  # OWASP Forgot Password Cheat Sheet (markdown) (R-123)
    "mfa-owasp": ("mfa-owasp.txt", None),  # OWASP Multifactor Authentication Cheat Sheet (markdown) (R-126)
    "money-stripe-currencies": ("money-stripe-currencies.txt", None),  # Stripe Docs, Supported currencies (markdown) (R-125)
    "money-pg-numeric": ("money-pg-numeric.txt", None),  # PostgreSQL docs, 8.1 Numeric Types (R-125)
    "money-pg-money": ("money-pg-money.txt", None),  # PostgreSQL docs, 8.2 Monetary Types (R-125)
    "orm-django-fetch-modes": ("orm-django-fetch-modes.txt", None),  # Django 6.1 docs, Fetch modes (R-167)
    "orm-django-optimization": ("orm-django-optimization.txt", None),  # Django 6.1 docs, Database access optimization (R-167)
    "orm-rails-querying": ("orm-rails-querying.txt", None),  # Rails Guides, Active Record Query Interface (R-167)
    "orm-sqlalchemy-loading": ("orm-sqlalchemy-loading.txt", None),  # SQLAlchemy 2.0 docs, Relationship Loading Techniques (R-167)
    "lic-agpl3": ("lic-agpl3.txt", None),  # GNU AGPL v3, SPDX copy (R-169)
    "lic-gpl3": ("lic-gpl3.txt", None),  # GNU GPL v3, SPDX copy (R-169)
    "lic-apache2": ("lic-apache2.txt", None),  # Apache License 2.0 (R-169)
    "lic-mit": ("lic-mit.txt", None),  # MIT License, Open Source Initiative (R-169)
    "sub-rosca": ("sub-rosca.txt", None),  # 15 U.S.C. 8403, Cornell LII (R-171)
    "sub-ca8-negopt": ("sub-ca8-negopt.txt", None),  # Custom Communications v. FTC, 8th Cir. 2025 (R-171)
    "sub-ftc-recodify-2026": ("sub-ftc-recodify-2026.txt", None),  # FTC, FR Doc. 2026-02866 (R-171)
    "sub-ftc-anprm-2026": ("sub-ftc-anprm-2026.txt", None),  # FTC, FR Doc. 2026-04952 (R-171)
    "sub-bgb-312k": ("sub-bgb-312k.txt", None),  # BGB section 312k, German original (R-171)
    "vat-oss-register": ("vat-oss-register.txt", None),  # European Commission, OSS portal, Register (R-173)
    "vat-oss-declare": ("vat-oss-declare.txt", None),  # European Commission, OSS portal, Declare and pay (R-173)
    "vat-hmrc-digital": ("vat-hmrc-digital.txt", None),  # HMRC guidance, digital services to consumers, updated 2022-03-28 (R-173)
    "mail-canspam": ("mail-canspam.txt", None),  # 15 U.S.C. 7704, Cornell LII (R-187)
    "mail-cfr316": ("mail-cfr316.txt", None),  # 16 CFR 316.3 primary purpose, Cornell LII (R-187)
    "mail-pecr22": ("mail-pecr22.txt", None),  # UK PECR 2003 regulation 22, legislation.gov.uk (R-187)
    "eaa-ie-si636": ("eaa-ie-si636.txt", None),  # Ireland S.I. 636/2023, transposing the European Accessibility Act (R-175)
    "eaa-ec": ("eaa-ec.txt", None),  # European Commission, European Accessibility Act page (R-175)
    "mcp-owasp": ("mcp-owasp.txt", None),  # OWASP MCP Security Cheat Sheet (R-180)
    "mcp-spec-security": ("mcp-spec-security.txt", None),  # MCP docs, Security Best Practices, version 2026-07-28 (R-180)
    "agent-owasp": ("agent-owasp.txt", None),  # OWASP AI Agent Security Cheat Sheet (R-182)
    "rag-owasp": ("rag-owasp.txt", None),  # OWASP RAG Security Cheat Sheet (R-183)
    "pd-gemini": ("pd-gemini.txt", None),  # Google Gemini API Additional Terms (R-186)
    "pd-openai": ("pd-openai.txt", None),  # OpenAI, Data controls in the OpenAI platform (R-186)
    "pd-anthropic": ("pd-anthropic.txt", None),  # Anthropic Privacy Center, organisation data retention, 2026-07-01 (R-186)
    "pd-anthropic-terms": ("pd-anthropic-terms.txt", None),  # Anthropic Commercial Terms, effective 2025-06-17 (R-186)
    "money-py-decimal": ("money-py-decimal.txt", None),  # Python docs, decimal module (R-125)
    "push-fcm-tokens": ("push-fcm-tokens.txt", None),  # Firebase docs, Best practices for FCM registration management (R-128)
    "edge-nginx-limit-req": ("edge-nginx-limit-req.txt", None),  # nginx.org, Module ngx_http_limit_req_module (R-133)
    "edge-nginx-blog-2017": ("edge-nginx-blog-2017.txt", None),  # NGINX Community Blog, Rate Limiting with NGINX (12 June 2017, with editor's note) (R-133)
    "apikeys-github-format": ("apikeys-github-format.txt", None),  # GitHub blog, Behind GitHub's new authentication token formats (2021) (R-083)
    "apikeys-github-partner": ("apikeys-github-partner.txt", None),  # GitHub Docs, Secret scanning partner program
    "apikeys-owasp-api2": ("apikeys-owasp-api2.txt", None),  # OWASP API Security Top 10 2023, API2 Broken Authentication (markdown)
    "sms-twilio-preventing-fraud": ("sms-twilio-preventing-fraud.txt", None),  # Twilio Verify docs, Preventing toll fraud (R-084)
    "sms-twilio-pumping-glossary": ("sms-twilio-pumping-glossary.txt", None),  # Twilio glossary, What is SMS pumping fraud
    "i18n-w3c-encoding": ("i18n-w3c-encoding.txt", None),  # W3C i18n, Choosing & applying a character encoding (R-085)
    "i18n-w3c-names": ("i18n-w3c-names.txt", None),  # W3C i18n, Personal names around the world
    "i18n-cldr-plurals": ("i18n-cldr-plurals.txt", None),  # Unicode CLDR, Plural Rules
    "serving-google-content-hosting": ("serving-google-content-hosting.txt", None),  # Google Online Security Blog, Content hosting for the modern web (2012) (R-086)
    "serving-mdn-nosniff": ("serving-mdn-nosniff.txt", None),  # MDN, X-Content-Type-Options
    "serving-mdn-disposition": ("serving-mdn-disposition.txt", None),  # MDN, Content-Disposition
    "serving-aws-presigned": ("serving-aws-presigned.txt", None),  # AWS S3 User Guide, Sharing objects with presigned URLs
    "children-ftc-coppa-2025": ("children-ftc-coppa-2025.txt", None),  # FTC, COPPA Rule final amendments, 90 FR (22 Apr 2025) (R-089)
    "children-uk-osa-s12": ("children-uk-osa-s12.txt", None),  # UK Online Safety Act 2023, s.12 (safety duties protecting children)
    "children-uk-osa-sch13": ("children-uk-osa-sch13.txt", None),  # UK Online Safety Act 2023, Sch. 13 (penalties)
    "google-senders": ("google-senders.txt", None),  # Google email sender guidelines
    "webdev-vitals": ("webdev-vitals.txt", None),  # web.dev Core Web Vitals (R-057)
    "w3c-wcag22-new": ("w3c-wcag22-new.txt", None),  # W3C WCAG 2.2
    "w3c-contrast": ("w3c-contrast.txt", None),
    "dora-2024": ("dora-2024.txt", 0),                 # DORA 2024 report, text with page breaks (PDF is 39 MB)
    # Google API Improvement Proposals (markdown from the aip-dev repository)
    "aip-151": ("aip-151.txt", None),
    "aip-154": ("aip-154.txt", None),
    "aip-158": ("aip-158.txt", None),
    "aip-164": ("aip-164.txt", None),
    "aip-180": ("aip-180.txt", None),
    "aip-185": ("aip-185.txt", None),
    "applied-llms": ("applied-llms.txt", None),       # Yan et al., applied-llms.org (2024)
    "genai-platform": ("genai-platform.txt", None),   # Chip Huyen, July 2024
    # Azure Architecture Center AI guidance (2026)
    "azure-ai-gateway": ("azure-ai-gateway.txt", None),
    "azure-ai-gateway-multi": ("azure-ai-gateway-multi.txt", None),
    "azure-ai-baseline-chat": ("azure-ai-baseline-chat.txt", None),
    # AWS Well-Architected Generative AI Lens (version of 2025-11-19, fetched 2026-11-28)
    "aws-genai-lens": ("aws-genai-lens.pdf", 8),
    # Search evaluation papers (fetched 2026-11-28); cited by PDF page
    "ir-joachims-2005": ("ir-joachims-2005.pdf", 0),
    "ir-thomas-2024": ("ir-thomas-2024.pdf", 0),
    # GPU serving write-ups (fetched 2026-11-28)
    "gpu-mooncake": ("gpu-mooncake.pdf", 0),
    "gpu-orca": ("gpu-orca.pdf", 0),
    "gpu-vllm": ("gpu-vllm.pdf", 0),
    "gpu-deepseek": ("gpu-deepseek.txt", None),
    "prov-openai-rate-limits": ("prov-openai-rate-limits.txt", None),
    "prov-openai-prompt-caching": ("prov-openai-prompt-caching.txt", None),
    "prov-openai-batch": ("prov-openai-batch.txt", None),
    "prov-anthropic-rate-limits": ("prov-anthropic-rate-limits.txt", None),
    "prov-anthropic-prompt-caching": ("prov-anthropic-prompt-caching.txt", None),
    "prov-anthropic-batch": ("prov-anthropic-batch.txt", None),
}


STOP = set("""the and for with that this from into then than are was were not but
its it's own any all can each per when what which who how one two get got has have had
use used using via out off too also only never ever every them they their there here
does done don't won't can't before after while about over under more most less much
such some same other else just may might must should would could will shall""".split())


def cards():
    out = {}
    for f in sorted((HERE / "cards").glob("*.md")):
        for block in re.split(r"\n### ", f.read_text())[1:]:
            cid = block.split("\n", 1)[0].strip()
            out[cid] = block
    return out


def record():
    """verified.tsv: where each card's quote was found when checked against its source (E-028)."""
    f = HERE / "verified.tsv"
    if not f.exists(): return []
    return [l.split("\t") for l in f.read_text().splitlines()[3:] if l and not l.startswith("#")]


def checked_line(cid, rows):
    for c, src, cited, result, date in rows:
        if c == cid:
            return f"checked: quote {result}, {src} {cited} ({date})"
    return "checked: no recorded check"


def source_url(key):
    """The source's original URL: source-urls.tsv first, else the first URL in a citing card file's header."""
    f = HERE / "source-urls.tsv"
    if f.exists():
        for l in f.read_text().splitlines():
            k, _, u = l.partition("\t")
            if k == key and u.startswith("http"): return u
    fam = key.rsplit("-", 1)[0]
    for f in sorted((HERE / "cards").glob("*.md")):
        text = f.read_text()
        if f"[doc {key}]" not in text: continue
        lines = [l for l in text.split("\n### ", 1)[0].splitlines() if "http" in l]
        for l in sorted(lines, key=lambda l: (key not in l, fam not in l)):
            m = re.search(r"https?://[^\s)]+", l)
            if m: return m.group(0).rstrip(".,;")
    return ""


def unavailable(key, what, keep):
    rows = [r for r in record() if r[1] == key and keep(r)]
    print(f"--- {key}: {what} is not on this machine (books and saved web pages are not shipped with the skill).")
    url = source_url(key)
    if url: print(f"source: {url}")
    for c, src, cited, result, date in rows:
        print(f"{c}: quote {result}, {cited} (checked {date})")
    if not rows: print("no recorded check matches; rely on the card's quote and say it was not re-read")


def _text_from_html(h):
    h = re.sub(r"(?is)<(script|style|noscript|svg|nav|header|footer)[^>]*>.*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr|section|pre)>", "\n", h)
    import html as _h
    t = _h.unescape(re.sub(r"<[^>]+>", " ", h))
    return "\n".join(l for l in (re.sub(r"[ \t]+", " ", x).strip() for x in t.splitlines()) if l)


def _norm(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\u2014", "-").replace("\u2013", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def fetch(key, force, cs):
    """T-011: fetch a web source the cards cite, save it where `page` looks, and check each citing card's quote on it."""
    import urllib.request, urllib.error
    if key not in WEB: print(f"unknown DOC {key}; see the [doc ...] keys in the cards' source lines"); return
    rel, off = WEB[key]; dest = HERE / "sources" / rel
    url = source_url(key)
    if not url: print(f"{key}: no URL recorded in source-urls.tsv or the card headers"); return
    if dest.exists() and not force: print(f"{key}: a saved copy already exists ({dest}); use --force to replace it"); return
    req = urllib.request.Request(url, headers={"User-Agent": "system-design-brain lookup.py (fetch)", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body, ctype = r.read(), r.headers.get("Content-Type", "")
            if r.headers.get("Content-Encoding", "") == "gzip":
                import gzip; body = gzip.decompress(body)
    except urllib.error.HTTPError as e:
        print(f"{key}: the site answered {e.code} for {url}; not retried (some sites refuse scripts)"); return
    except Exception as e:
        print(f"{key}: could not fetch {url} ({e})"); return
    dest.parent.mkdir(exist_ok=True)
    if "pdf" in ctype or url.lower().endswith(".pdf") or body[:4] == b"%PDF":
        pdf = dest.with_suffix(".pdf"); pdf.write_bytes(body)
        if rel.endswith(".pdf"): text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
        else:
            text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
            dest.write_text(text)
    else:
        text = _text_from_html(body.decode("utf-8", errors="replace")) if "<" in body[:2000].decode("utf-8", "replace") else body.decode("utf-8", errors="replace")
        dest.write_text(text)
    print(f"{key}: saved {url} -> {dest} ({len(text.split())} words)")
    rows = {r[0]: r for r in record()}; page = _norm(text); missing = 0
    for cid, b in cs.items():
        if f"[doc {key}]" not in field(b, "source"): continue
        q = field(b, "evidence").strip().strip('"\u201c\u201d')
        found = _norm(q) in page; missing += not found
        when = rows.get(cid, [None] * 5)[4] or "no recorded date"
        print(f"  {cid}: quote {'found on today' + chr(39) + 's copy' if found else 'NOT found on today' + chr(39) + 's copy; the card was checked against the copy of ' + when + ' (verified.tsv)'}")
    if missing and len(text.split()) < 400:
        dest.unlink(missing_ok=True)
        print(f"  today's copy is only {len(text.split())} words and lacks a cited quote: probably a bot check or a moved page; not kept. Open {url} in a browser.")


def field(block, name):
    m = re.search(rf"^- {name}: (.+)$", block, re.M)
    return m.group(1).strip() if m else ""


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__); return
    cmd, args, cs = argv[1], argv[2:], cards()
    if cmd == "index":
        for cid, b in cs.items():
            print(f"{cid} | {re.sub(r'\s*\([^)]*\)\s*$', '', field(b, 'ask'))[:120]}")
    elif cmd == "search":
        # BM25 over substring counts (k1=1.2, b=0.75): rare words weigh more,
        # long cards less. Replaced a plain match count in E-018, which lost
        # 18 points of recall as the brain grew from 132 to 234 cards.
        import math
        # Query words are cleaned as in the E-019 test: lowercase words of 3+
        # letters, stopwords dropped. Pass the whole design point, not 2-3
        # keywords: whole points found 43% of the right cards in the top 15,
        # 3 keywords 24% (E-019, 282 cards).
        words = [w for w in re.findall(r"[a-z][a-z'-]{2,}", " ".join(args).lower()) if w not in STOP] or [w.lower() for w in args]
        low = {cid: b.lower() for cid, b in cs.items()}
        n, avg = len(low), sum(map(len, low.values())) / len(low)
        df = {w: sum(w in t for t in low.values()) for w in set(words)}
        scored = []
        for cid, t in low.items():
            s = sum(math.log(1 + (n - df[w] + 0.5) / (df[w] + 0.5)) * t.count(w) * 2.2
                    / (t.count(w) + 1.2 * (0.25 + 0.75 * len(t) / avg)) for w in words if w in t)
            if s: scored.append((-s, cid))
        for s, cid in sorted(scored)[:20]:  # 20 since E-025 (was 15)
            m = sum(w in low[cid] for w in words)
            print(f"{m}/{len(words)} {cid} | {field(cs[cid], 'ask')[:110]}")
    elif cmd == "show":
        rows = record()
        for cid in args:
            b = cs.get(cid)
            if not b:
                print(f"## {cid}: not found (run: lookup.py search <word>)"); continue
            lines = [f"## {cid}", "ask: " + field(b, "ask"), "drives: " + field(b, "drives"), "branches:"]
            in_branches = False
            for l in b.splitlines():  # every branch line (E-028: lines not starting "if" were dropped before)
                if l.startswith("- branches:"): in_branches = True; continue
                if in_branches and l.startswith("  "): lines.append(l.strip()); continue
                in_branches = False
                s = l.strip()
                if s.startswith("- skip when") or s.startswith("- story") or s.startswith("- books differ"):
                    lines.append(s)
            lines += ["source: " + field(b, "source"), "evidence: " + field(b, "evidence"), checked_line(cid, rows)]
            print("\n".join(lines) + "\n")
    elif cmd == "fetch" and args:
        fetch(args[0], "--force" in args[1:], cs)
    elif cmd == "page" and args and args[0] in WEB:
        rel, off = WEB[args[0]]
        src = HERE / "sources" / rel
        if not src.exists():
            if off is not None and len(args) > 1:
                unavailable(args[0], f"the saved copy ({rel})", lambda r: r[2] == f"p. {args[1]}")
            else:
                ws = [w.lower() for w in args[1:]]
                unavailable(args[0], f"the saved copy ({rel})", lambda r: all(w in r[2].lower() for w in ws))
            return
        if off is not None and rel.endswith(".txt"):  # text kept with form feeds between pages
            page = int(args[1]); pages = src.read_text().split("\f")
            print(f"--- {args[0]} cited p.{page}\n" + re.sub(r"\n\s*\n+", "\n", pages[page + off - 1])); return
        if off is not None:
            page = int(args[1]); p = page + off
            txt = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(src), "-"],  # plain: two-column papers
                                 capture_output=True, text=True).stdout
            print(f"--- {args[0]} cited p.{page} = pdf p.{p}\n" + re.sub(r"\n\s*\n+", "\n", txt)); return
        words = [w.lower() for w in args[1:]]
        secs = re.split(r"\n(?=## )", src.read_text())
        hits = [s for s in secs if all(w in s.split("\n", 1)[0].lower() for w in words)] if words else secs
        print(f"--- {args[0]} (saved copy; the fetch date is in the header of the card file that cites it)\n" + "\n".join(hits or ["no section heading matches"]))
    elif cmd == "page":
        book, page = args[0], int(args[1])
        rel, off = BOOKS[book]
        pdf = BOOKS_DIR / rel
        if not pdf.exists():
            unavailable(book, f"the book ({rel}; looked in {BOOKS_DIR}, set SD_BOOKS_DIR to change)",
                        lambda r: r[2] == f"p. {page}"); return
        if isinstance(off, list):  # stepped offsets: [(first cited page, offset), ...]
            off = [o for first, o in off if page >= first][-1]
        p = page + off
        txt = subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), str(pdf), "-"],
                             capture_output=True, text=True).stdout
        print(f"--- {book} cited p.{page} = pdf p.{p}\n" + re.sub(r"\n\s*\n+", "\n", txt))
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)
