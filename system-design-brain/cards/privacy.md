# Privacy law duties with deadlines (GDPR)

Source, fetched 2026-12-04:
- privacy-gdpr: Regulation (EU) 2016/679, the General Data Protection Regulation, Articles 3, 12, 27, 28, 33, 34 and 83 in the original version as adopted by the EU, from legislation.gov.uk (The National Archives); EUR-Lex refused automated requests. Cited by article.
- privacy-gdpr-transfers: GDPR Articles 44, 45, 46 and 49 as adopted, from legislation.gov.uk, fetched 2026-12-05 (added R-172). privacy-ec-adequacy: European Commission, "Adequacy decisions", https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en, fetched 2026-12-05. Court records on the EU-US Data Privacy Framework challenge could not be fetched (EUR-Lex returned an empty 202; the Court of Justice case page is a script app).

Added R-190, fetched 2026-12-05, cited by paragraph:
- ecfr-64-1200: 47 CFR 64.1200 (the FCC's TCPA rules), eCFR current to 30 November 2026, https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200 (fetched through eCFR's API; the web page served a bot check).
- fcc-24-17: FCC, Declaratory Ruling on AI technologies and the TCPA, FCC 24-17 (8 February 2024), https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf.

Added R-079, fetched 2026-12-04, cited as whole documents:
- cookies-edpb-taskforce: European Data Protection Board, "Report of the work undertaken by the Cookie Banner Taskforce" (adopted 17 January 2023).
- cookies-edpb-guidelines: EDPB, "Guidelines 2/2023 on Technical Scope of Art. 5(3) of ePrivacy Directive", version 2.0 (adopted 7 October 2024).
- cookies-uk-sch12: UK Data (Use and Access) Act 2025, section 112 and Schedule 12 (new Schedule A1 to the Privacy and Electronic Communications Regulations), in force 5 February 2026, from legislation.gov.uk. The ICO's guidance pages refused automated requests.
- children-ftc-coppa-2025: US Federal Trade Commission, "Children's Online Privacy Protection Rule", final rule, Federal Register document 2025-05904 (22 April 2025), text from the GPO PDF on govinfo.gov (the Federal Register's full-text page returned a bot check); children-uk-osa-s12, children-uk-osa-sch13: UK Online Safety Act 2023, section 12 and Schedule 13, from legislation.gov.uk (Ofcom's pages returned 403) (added R-089).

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

### privacy.cookie-consent
- phase: data
- ask: Which cookies, pixels, local storage or other trackers does the product place or read on users' devices, which of them run before the user has chosen, and does the banner make refusing as easy as accepting?
- drives: An inventory of every tracker, including third-party scripts and tracking pixels; which are strictly necessary; whether analytics and advertising load only after consent (EU) or after notice with a way to object (UK, own-service statistics only); the banner's buttons and colours; a permanent way to change the choice later.
- branches:
  - if a tracker is strictly necessary for the service the user asked for (login session, cart, remembered settings) -> no consent is needed, in the UK expressly so (cookies-uk-sch12, Schedule A1 para 4); the EDPB found some sites labelling cookies "essential" inaccurately (cookies-edpb-taskforce).
  - if it is not cookies but pixels, links with tracking parameters, local storage, or identifiers read from the device -> the same rule applies; the EDPB's guidelines cover URL and pixel tracking, local processing, IP-based tracking and unique identifiers (cookies-edpb-guidelines).
  - if users in the EU see a banner with an accept button but no reject option on that layer -> a vast majority of EU authorities consider it an infringement; pre-ticked boxes are not consent either (cookies-edpb-taskforce).
  - if the reject option is a faint link while "accept all" is a bright button -> colours and contrast are judged case by case, and a design that is obviously misleading makes the consent invalid (cookies-edpb-taskforce).
  - if users want to change their mind -> give an easily reached way to withdraw at any time, such as a small permanent icon (cookies-edpb-taskforce).
  - if the users are in the UK and the tracker only collects statistics about how your service or website is used to improve it -> since 5 February 2026 consent is not required, provided users get clear and comprehensive information, a simple free way to object, and the data is shared only with those helping you make the improvements (cookies-uk-sch12, Schedule A1 para 5).
  - if analytics are third-party products that also use the data for their own purposes -> [inferred] the UK statistics exception does not fit, and EU consent rules apply in any case; load them only after consent.
- skip when: [inferred] The product sets only strictly necessary cookies and loads no third-party scripts.
- story: The EDPB taskforce, formed to coordinate the handling of cookie-banner complaints filed by the privacy group NOYB, listed the practices it found: no reject button on the first layer, pre-ticked boxes, reject as a link, deceptive colours and contrast, "legitimate interest" in the banner's deeper layers, essential cookies inaccurately classified, and no way back to withdraw (cookies-edpb-taskforce).
- source: EDPB, "Report of the work undertaken by the Cookie Banner Taskforce" (17 January 2023) [doc cookies-edpb-taskforce]
- evidence: "a vast majority of authorities considered that the absence of refuse/reject/not consent options on any layer with a consent button of the cookie consent banner is not in line with the requirements for a valid consent"

### privacy.children-and-age-checks
- phase: scale-and-stakes
- ask: Could children use the product (a game, a chat feature, homework help, a social app), and if so, does the design know who is under 13 in the US or a child in the UK, get the right consent before collecting or sharing their data, and keep harmful content away from them?
- drives: Whether the product is directed to children or will knowingly have child users; age gates and age checks; parental consent flows; which third parties (ad networks, analytics) receive children's data; retention limits; a written security programme; content controls.
- branches:
  - if the product is directed to children under 13, or you know you collect personal information from them -> COPPA applies, with notice to parents and verifiable parental consent (children-ftc-coppa-2025).
  - if children's data would go to third parties such as ad networks -> the 2025 amendments require separate verifiable parental consent for those disclosures; a parent can agree to collection without agreeing to disclosure, except where disclosure is integral to the service (children-ftc-coppa-2025).
  - if you keep children's data -> publish a written data retention policy and keep it only as long as reasonably necessary; the rule prohibits keeping it indefinitely (children-ftc-coppa-2025).
  - if you hold children's data at all -> maintain a written information security programme with safeguards suited to the data's sensitivity and the operator's size, and name someone to run it (children-ftc-coppa-2025).
  - if you collect face, voice or other biometric data, or government identifiers -> they now count as personal information under the rule (children-ftc-coppa-2025).
  - on timing -> the amended rule took effect on 23 June 2025, and most of it had to be complied with by 22 April 2026 (children-ftc-coppa-2025).
  - if UK children can reach the most harmful kinds of content on the service -> the Online Safety Act requires age verification or age estimation that is "highly effective at correctly determining whether or not a particular user is a child" (children-uk-osa-s12); fines can reach the greater of £18 million and 10% of qualifying worldwide revenue (children-uk-osa-sch13).
  - if the product is an AI chat or companion feature -> [inferred] assume children will try it, decide before launch whether it will be age-gated, and keep conversation data out of third-party advertising and training without the consents above.
- skip when: [inferred] A business-to-business product sold to companies, with no consumer sign-up.
- story: The FTC's own summary of the change: because operators must now get separate consent for third-party disclosures, parents "will have to provide consent for disclosures to third parties such as ad networks" (children-ftc-coppa-2025).
- source: FTC, Children's Online Privacy Protection Rule, final rule, 90 Federal Register (22 April 2025) [doc children-ftc-coppa-2025]
- evidence: "operators must obtain separate verifiable parental consent for disclosures to third parties"

### privacy.transfers-outside-eu
- phase: data
- ask: Where will EU users' personal data be stored or read from (the founders' own country, a cloud region, a model API, a support tool), does each destination have an EU adequacy decision, and if not, which Article 46 safeguard covers the transfer?
- drives: Hosting region and vendor choice; the transfer basis recorded for each processor (adequacy or standard contractual clauses); where founders and support staff read data from; the privacy notice.
- branches:
  - if personal data from the EU goes to a country outside it, including onward transfers from there -> the transfer may take place only if the conditions of Chapter V are met (Art. 44).
  - if the destination has an adequacy decision -> no specific authorisation is needed (Art. 45(1)). The Commission's list on 5 December 2026: Andorra, Argentina, Brazil, Canada (commercial organisations), Faroe Islands, Guernsey, Israel, Isle of Man, Japan, Jersey, New Zealand, Republic of Korea, Switzerland, the United Kingdom, the United States (commercial organisations participating in the EU-US Data Privacy Framework), Uruguay and the European Patent Organisation (privacy-ec-adequacy).
  - if a US provider will hold the data -> the US entry covers only organisations participating in the EU-US Data Privacy Framework; confirm the provider participates, or use a safeguard below (privacy-ec-adequacy).
  - if the destination has no adequacy decision, as for most founders' home countries -> use an Article 46 safeguard; standard data protection clauses adopted by the Commission need no authorisation from a supervisory authority, and the others are binding corporate rules, approved codes of conduct and approved certifications, the last two with binding commitments from the recipient (Art. 46(2)).
  - if you hope to rely on the person's consent or on contract necessity instead -> Article 49's derogations apply only when there is neither adequacy nor a safeguard; consent must be explicit and given after the person is told the risks, and the last-resort ground covers only transfers that are not repetitive and concern a limited number of people, with the supervisory authority informed (Art. 49(1)).
  - if the founders or support staff read EU users' data from outside the EU -> [inferred] treat that access as a transfer to their country and cover it like any other.
  - if a decision you rely on might change -> the Commission reviews adequacy decisions periodically (it published its first review of the US framework on 9 October 2024) (privacy-ec-adequacy); [from secondary sources, court records not fetched] the framework's decision has been challenged in the EU courts, so check its status before relying on it alone.
- skip when: [inferred] No users in the EU and no personal data from EU customers.
- story: The list moves: the Commission renewed the UK decisions in December 2025, adopted mutual adequacy decisions with Brazil on 27 January 2026, and announced steps toward a mutual arrangement with Kenya on 16 November 2026 (privacy-ec-adequacy).
- source: Regulation (EU) 2016/679 (GDPR), section "Article 46" (also Articles 44, 45 and 49) [doc privacy-gdpr-transfers]
- evidence: "standard data protection clauses adopted by the Commission in accordance with the examination procedure referred to in Article 93(2)"

### privacy.us-calls-and-texts
- phase: integrations
- ask: If the product calls or texts people in the US with an autodialer, a prerecorded message or an AI voice (reminders, follow-ups, marketing, an AI receptionist calling back), which consent does each kind of message need, at what hours may it go out, and how are opt-outs taken and honoured?
- drives: Consent records per phone number and their scope (informational or marketing); the do-not-call list and registry checks; quiet hours by the recipient's local time; opt-out words and how fast they take effect; which messages count as telemarketing.
- branches:
  - if a call or text uses an autodialer or an artificial or prerecorded voice to a mobile number -> it needs the called party's prior express consent, unless made for emergency purposes (64.1200(a)(1)).
  - if it advertises or is telemarketing -> it needs prior express written consent (64.1200(a)(2)); so does a prerecorded telemarketing call to a residential line (64.1200(a)(3)).
  - if the voice is generated by AI -> the FCC confirmed in February 2024 that "artificial or prerecorded voice" covers AI technologies that generate human voices, so these calls need prior express consent (FCC 24-17, para. 2).
  - if people reply to opt out -> a caller may designate exclusive ways to revoke consent, among them a reply text with stop, quit, end, revoke, opt out, cancel or unsubscribe; a caller that designates none must process revocation made "by any reasonable means"; one confirmation text is allowed if it contains no marketing (64.1200(a)(10)–(12)).
  - if it is a telephone solicitation -> not before 8 a.m. or after 9 p.m. in the called party's local time, and not to numbers on the national do-not-call registry, checked against a copy no more than 31 days old (64.1200(c)(1)–(2)).
  - if someone asks not to be called -> keep a written do-not-call policy and honour the request within a reasonable time, at most ten business days (64.1200(d)).
  - if the messages are healthcare reminders, fraud alerts or delivery notices -> narrow exemptions apply, limited in purpose, length (160 characters for a text) and frequency, each message carrying an opt-out (64.1200(a)(9)).
  - in every case -> [inferred] store each number's consent with its scope, source, time and the words shown, because the caller has to prove it; several states add their own telemarketing and call-recording rules, so check where recipients live. Not legal advice.
- skip when: [inferred] The product never calls or texts US numbers.
- story: The FCC's reason for its 2024 ruling: voice cloning can convince a called party that a trusted person or a family member needs them to act; requiring consent lets people refuse such calls, or know to be careful when they get one (FCC 24-17, para. 6).
- source: 47 CFR 64.1200, eCFR (also FCC 24-17, doc fcc-24-17) [doc ecfr-64-1200]
- evidence: "This period may not exceed ten (10) business days from the receipt of such request."
