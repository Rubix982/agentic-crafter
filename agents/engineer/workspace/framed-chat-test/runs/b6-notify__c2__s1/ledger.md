# Design-question ledger — central notification service

_Updated after reply 1._

### Q1 · How many users at launch and in a year, and could one machine carry that?
**Status:** decided
5M users across iOS, Android, web; many sending teams. Not a small system, so most later questions apply. Growth over a year not stated.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · Roughly how many requests at peak, and how big do marketing campaigns get?
**Status:** open
Asked in reply 1. A campaign to all 5M users = 5M requests; this sets the marketing path's capacity and how long a campaign takes under Twilio/SES rate limits.
Source: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18 (card "Peak load and size")

### Q3 · Can it all start as one program, or must some part run or ship separately now?
**Status:** decided
User's plan: one central notification service, fed by Kafka, Postgres for preferences/tokens, FCM/APNs/Twilio/SES for sending.
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q4 · Does the caller need the answer now, or can the work finish later?
**Status:** open
Sending is async via Kafka (decided). Open: do sending teams need delivery status back? If yes, a separate status topic keyed by idempotency_key; request schema unchanged.
Source: Xu, System Design Interview, ch. 1 pdf pp. 25–26; Nygard, Release It!, ch. 5 pp. 141–143; also p. 40 (card "Now or later")

### Q5 · When a send is retried (Kafka redelivery, provider failure), is retrying safe?
**Status:** open (proposed in schema)
Proposed: sender-chosen idempotency_key, service records sent keys and checks before sending; small window remains. Open: are today's duplicates retries, or two teams sending the same event? The latter needs one owner per type, not a key.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q6 · Which rules must never break — promotions never reach an opted-out user, security notices always go out?
**Status:** open (proposed in schema)
Proposed: no category in the request; category fixed per registered notification type, reviewed by the platform team. Fallback (category field per request) makes opt-out depend on every team labelling correctly. Grey cases ("shipped + 10% off") get settled in the registry. Depends on user accepting the registry step.
Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q7 · Under overload, which features must keep working — can a marketing campaign delay a security notice?
**Status:** open (proposed)
Proposed: separate topics/consumers for security / transactional / marketing (at least marketing alone), same schema on each. Depends on Q2.
Source: Adkins et al., Secure and Reliable Systems, ch. 8 pp. 151–152, 180; Nygard, Release It!, ch. 5 pp. 115–119, 121–122, 131; also p. 88; Beyer et al., SRE Workbook, ch. 2 pp. 39–40 (card "Degrade in order")

### Q8 · How old can a notification get before sending it is wrong?
**Status:** open (proposed in schema)
Proposed: optional expires_at; drop if not sent by then. Per-type defaults not yet discussed.
Source: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16 (card "Staleness")

### Q9 · Will contact details and preferences live in several places, and which copy is official?
**Status:** open
Request carries only user_id (proposed). Asked: does email/phone/preferences belong to this service's Postgres or an account service? If account service, call at send time or sync a copy and pick a winner.
Source: Kleppmann, Data-Intensive Applications, ch. 11 pp. 452–454, 457–463; ch. 5 pp. 168–174 (card "Copies and the official record")

### Q10 · Which actions would do most harm if a sender misused its access?
**Status:** open (proposed)
A buggy or compromised service could SMS all 5M users (cost, phishing from a trusted number). Proposed: per-team Kafka credentials, registry records which service may send which type, per-type rate limits.
Source: Adkins et al., Secure and Reliable Systems, ch. 2 pp. 25–26; ch. 5 pp. 63–65, 75, 81–85; ch. 9 pp. 211–212 (card "Misused access")

### Q11 · Must the system keep personal data, and for how long?
**Status:** open (proposed)
`data` map may carry addresses/order contents that sit in Kafka for its retention period. Proposed: IDs and only what the template shows. Retention not yet discussed.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q12 · Is this replacing existing senders all at once or one function at a time?
**Status:** open (proposed)
Each team's own email/push code is being replaced. Proposed: one type at a time, old sender switched off in the same release, else migration itself causes duplicates.
Source: Evans, Domain-Driven Design, ch. 14 pdf pp. 296, 322, 325 (card "Replacing a system")

### Q13 · Which services can't you work without, and are they as reliable as your own promise?
**Status:** open (not yet raised)
FCM, APNs, Twilio, SES each fail and rate-limit independently; whether one provider's outage stalls the others' sends is undecided.
Source: Nygard, Release It!, ch. 4 pp. 102–105; Beyer et al., SRE Workbook, ch. 2 pp. 40–41; ch. 7 pp. 136, 140–141; Adkins et al., Secure and Reliable Systems, ch. 8 pp. 171–172; ch. 4 p. 48 (card "Dependencies")

### Q14 · What keeps piling up while the system runs, and what removes or limits it?
**Status:** open (not yet raised)
Sent-key records (Q5) and any send log in Postgres grow forever without a retention window.
Source: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198 (card "Things that pile up")

### Q15 · Which early choices might need reversing later, and at what cost?
**Status:** open (not yet raised)
Protobuf field numbers and the notifications.v1 package are permanent once teams publish; the registry-vs-category choice (Q6) is costly to reverse after many teams migrate.
Source: Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 44–46; Martin, Clean Architecture, ch. 30 pdf p. 260; ch. 25 pdf pp. 217–218; ch. 32 pdf p. 266; Evans, Domain-Driven Design, ch. 4 pdf pp. 77, 79–80 (card "Reversible choices")
