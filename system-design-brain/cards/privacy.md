# Privacy law duties with deadlines (GDPR)

Source, fetched 2026-12-04:
- privacy-gdpr: Regulation (EU) 2016/679, the General Data Protection Regulation, Articles 3, 12, 27, 28, 33, 34 and 83 in the original version as adopted by the EU, from legislation.gov.uk (The National Archives); EUR-Lex refused automated requests. Cited by article.

These cards say what the text requires; they are not legal advice. Which personal data to collect and how soon to delete it is in ddia.personal-data; what to log for investigations in bsrs.investigation-logging.

### privacy.breach-72-hours
- phase: security
- ask: If personal data leaks (a bucket or database left open, a stolen key, a vendor's breach), who notices, who decides within 72 hours whether to tell the regulator, and can the logs say what was exposed and for how many people?
- drives: Detection and access logging that can answer "which records, how many people"; a short written breach procedure and a register of every breach; contracts that make vendors report breaches to you promptly; encryption of personal data at rest.
- branches:
  - if a breach is discovered -> notify the supervisory authority without undue delay and, where feasible, within 72 hours of becoming aware of it, unless it is unlikely to result in a risk to people; a later notification must give the reasons for the delay (Art. 33(1)).
  - if you do not yet know everything -> the notice can come in phases; it must describe what happened, the categories and approximate numbers of people and records, a contact point, the likely consequences and the measures taken (Art. 33(3)–(4)).
  - if the breach happens at a vendor that processes data for you -> the vendor must notify you without undue delay (Art. 33(2)); [inferred] your own 72 hours start when you become aware, so the contract should say how fast the vendor tells you.
  - if the breach is likely to put people at high risk -> tell them too, without undue delay and in clear and plain language, unless, among other exceptions, the data was unintelligible to anyone unauthorised, such as by encryption (Art. 34).
  - in every case -> record every breach, reported or not: the facts, its effects and the remedial action taken (Art. 33(5)).
  - if logs cannot say which records were read -> [inferred] you cannot estimate the numbers the notice requires; see bsrs.investigation-logging.
- skip when: [inferred] No users in the EU; other jurisdictions set their own deadlines, so look them up rather than skipping the procedure.
- story: Article 33 fixes the clock at the moment of awareness, not of certainty: the regulation allows the details to follow in phases, but not the first notice (Art. 33(1), (4)).
- source: Regulation (EU) 2016/679 (GDPR), section "Article 33" [doc privacy-gdpr]
- evidence: "not later than 72 hours after having become aware of it"

### privacy.processors-and-requests
- phase: data
- ask: Which outside services handle your users' personal data for you (hosting, database, email, analytics, error tracking, model APIs), is there a data processing contract with each, and can the product find, export and delete one person's data within a month of the request?
- drives: A list of processors and their sub-processors with signed data processing terms; a per-person data map across stores, logs and vendors; tooling for access, export and deletion requests; an EU representative if the company is outside the EU.
- branches:
  - if the company is outside the EU but offers goods or services to people in the EU, paid or free, or monitors their behaviour there -> the regulation applies (Art. 3(2)), and the company must designate a representative in the Union in writing, unless its processing is occasional, not of special categories on a large scale, and unlikely to result in risk (Art. 27).
  - if a vendor processes personal data for you -> use only processors that give sufficient guarantees, under a contract requiring processing only on your documented instructions, confidentiality, security, authorised sub-processors only, help with people's requests, deletion or return of the data at the end, and audits (Art. 28(1), (3)).
  - if the vendor uses its own vendors -> that needs your prior written authorisation; under a general authorisation it must tell you of changes so you can object (Art. 28(2)).
  - if a person asks for access, correction, deletion or a copy of their data -> act without undue delay and within one month of receipt; it can be extended by two further months for complex or numerous requests, but the person must be told so, with reasons, within the first month; it is free unless requests are manifestly unfounded or excessive (Art. 12(3), (5)).
  - if a person's data is spread across services with no shared identifier -> [inferred] each request becomes a manual search; put the user ID into every store, log and vendor export from the start.
  - if you weigh the risk -> processor and breach-notification duties (Articles 25 to 39) carry fines up to €10 million or 2% of worldwide annual turnover, whichever is higher; people's rights (Articles 12 to 22) and the basic principles carry up to €20 million or 4% (Art. 83(4)–(5)).
- skip when: [inferred] No users in the EU and no plans for any; check the law where your users are.
- story: Article 12's clock runs from receipt of the request, and even an extension has to be announced, with reasons, inside the first month (Art. 12(3)).
- source: Regulation (EU) 2016/679 (GDPR), section "Article 28" (also Articles 3, 12, 27 and 83) [doc privacy-gdpr]
- evidence: "the controller shall use only processors providing sufficient guarantees"
