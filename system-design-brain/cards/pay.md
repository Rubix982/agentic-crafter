# Payment events and email delivery (provider documentation)

Sources, fetched 2026-12-04, saved in the skill's sources/ folder; cited by page and section, no page numbers:
- doc stripe-webhooks: Stripe Docs, "Receive Stripe events in your webhook endpoint", https://docs.stripe.com/webhooks
- doc stripe-idempotency: Stripe API reference, "Idempotent requests", https://docs.stripe.com/api/idempotent_requests
- doc webhooks-github-bp, webhooks-github-validate, webhooks-github-failed: GitHub Docs, "Best practices for using webhooks", "Validating webhook deliveries" and "Handling failed webhook deliveries", fetched 2026-12-04 (added R-120).
- doc money-stripe-currencies: Stripe Docs, "Supported currencies" (Markdown); doc money-pg-numeric, money-pg-money: PostgreSQL documentation, "Numeric Types" and "Monetary Types" (current version); doc money-py-decimal: Python documentation, "decimal — Decimal fixed-point and floating-point arithmetic"; fetched 2026-12-04 (added R-125).
- Added R-190, fetched 2026-12-05: doc stripe-connect-accounts, stripe-destination-charges, stripe-direct-charges: Stripe Docs, "Connected account types" (legacy account types), "Create destination charges" and "Create direct charges", https://docs.stripe.com/connect/accounts and /connect/destination-charges, /connect/direct-charges.
- doc google-senders: Google Workspace Admin Help, "Email sender guidelines", https://support.google.com/a/answer/81126
- doc pay-stripe-pci-guide: Stripe, "A guide to PCI compliance", https://stripe.com/guides/pci-compliance (added R-065)
- doc pay-stripe-security-guide: Stripe Docs, "Integration security guide", https://docs.stripe.com/security/guide
- doc pay-pcissc-saqa-2025: PCI Security Standards Council blog, "Important Updates Announced for Merchants Validating to Self-Assessment Questionnaire A" (30 January 2025)
- doc webhooks-standard: Standard Webhooks specification (standard-webhooks/standard-webhooks on GitHub, spec/standard-webhooks.md); doc webhooks-owasp-ssrf: OWASP Server-Side Request Forgery Prevention Cheat Sheet; both fetched 2026-12-04 as markdown, cited by "## " section (added R-076)
- Added R-171, fetched 2026-12-05, cited as whole documents: doc sub-rosca: 15 U.S.C. 8403 (Restore Online Shoppers' Confidence Act), Cornell LII; doc sub-ca8-negopt: Custom Communications, Inc. v. FTC, No. 24-3137 (8th Cir., filed 8 July 2025), from the court's ECF host (its media host's TLS certificate did not match and was not bypassed); doc sub-ftc-recodify-2026: FTC final rule restoring the pre-2024 Negative Option Rule text, 91 FR (12 February 2026), FR Doc. 2026-02866, from govinfo.gov; doc sub-ftc-anprm-2026: FTC advance notice of proposed rulemaking on the Negative Option Rule (13 March 2026), FR Doc. 2026-04952, from govinfo.gov; doc sub-bgb-312k: Bürgerliches Gesetzbuch § 312k (German original, gesetze-im-internet.de; the official English translation predates the section). California's Automatic Renewal Law (leginfo.legislature.ca.gov) refused a plain fetch (403) and is not used.
- Added R-173, fetched 2026-12-05, cited as whole documents: doc vat-oss-register and vat-oss-declare: European Commission, VAT One Stop Shop portal, "Register" and "Declare and pay" pages, https://vat-one-stop-shop.ec.europa.eu/; doc vat-hmrc-digital: HMRC, "The VAT rules if you supply digital services to private consumers" (gov.uk; last updated 28 March 2022).
- Added R-187, fetched 2026-12-05, cited as whole documents: doc mail-canspam: 15 U.S.C. 7704 (CAN-SPAM Act requirements), Cornell LII; doc mail-cfr316: 16 CFR 316.3 ("Primary purpose"), Cornell LII; doc mail-pecr22: UK Privacy and Electronic Communications (EC Directive) Regulations 2003, regulation 22, legislation.gov.uk. The FTC's CAN-SPAM compliance guide refused a plain fetch (403) and is not used.

General idempotency and retries are in the ddia.* and aip.* cards; secrets in websec.secrets-out-of-code.

### pay.webhook-events
- phase: integrations
- ask: When the payment provider (or GitHub, or any other service) calls your webhook, do you verify that the call is genuine, answer quickly, stay correct if the same event arrives twice or out of order, and recover the deliveries you missed?
- drives: Signature verification on the raw request body; a fast 2xx response with the real work done afterwards; a table of processed event IDs; handlers that do not depend on event order; reconciliation for missed events, and a redelivery job where the provider does not retry.
- branches:
  - if events are trusted without checking the signature -> an attacker can send fake events that fulfil orders, grant access or change records; verify the Stripe-Signature header against the endpoint's signing secret before trusting any field ("Verify webhook signatures").
  - if a framework parses or reformats the body -> signature checks fail; verification needs the raw body ("Verify webhook signatures").
  - if the handler does slow work before replying -> it can time out and be retried; return a 2xx quickly, before complex logic ("Create a handler function").
  - if the same event can arrive twice -> record processed event IDs and skip ones already handled; occasionally two separate Event objects describe the same change, so also key on the object ID and event type ("Handle duplicate events").
  - if the code assumes events arrive in the order they happened -> Stripe does not guarantee order; do not depend on it, and do not use the created timestamp to order events ("Event ordering").
  - if the endpoint is down -> in live mode Stripe retries delivery for up to three days with exponential backoff; make sure handlers are safe to replay. ("Retry behavior")
  - if signatures are compared in your own code -> use a constant-time comparison, never a plain == (webhooks-github-validate), and reject timestamps outside a tolerance: Stripe's libraries default to 5 minutes, and a tolerance of 0 switches the check off ("Verify webhook signatures").
  - if deliveries can spike (Stripe's example: the start of the month, when all subscriptions renew) -> put events on a queue and process them at a rate the system can bear ("Handle events asynchronously").
  - if the provider is GitHub -> reply with a 2XX within 10 seconds or the delivery counts as failed, and GitHub does not redeliver failed deliveries automatically: run a scheduled job that finds failed deliveries and redelivers them through the API (webhooks-github-bp; webhooks-github-failed).
  - if the provider adds event types or actions over time -> check both the event type and the action before processing; GitHub's X-GitHub-Delivery ID stays the same on redelivery, so it serves as the duplicate and replay check (webhooks-github-bp).
- skip when: [inferred] Never, once real payments flow.
- story: The page's own warning: without verification, fake webhook events could trigger fulfilling orders or granting account access ("Verify webhook signatures").
- source: Stripe Docs, "Receive Stripe events in your webhook endpoint", section "Handle duplicate events" (also "Event ordering", "Verify webhook signatures") [doc stripe-webhooks]
- evidence: "Webhook endpoints might occasionally receive the same event more than once."

### pay.idempotency-keys
- phase: integrations
- ask: When your code retries a payment request after a timeout or network error, will the provider treat it as the same request, or charge twice?
- drives: Generating one idempotency key per logical operation (not per attempt); storing it with your own record of the operation; retry logic that reuses the key; what happens to keys after a day.
- branches:
  - if retries send a new key each time -> the provider cannot tell them apart; generate the key once per operation (Stripe suggests a V4 UUID) and reuse it on every retry ("Idempotent requests").
  - if the first attempt's result is unknown -> for API v1, Stripe saves the status code and body of the first request with a key and returns them for retries, including 500 errors ("Idempotent requests").
  - if a retry changes the parameters -> Stripe compares them with the original request and returns an error rather than doing something different ("Idempotent requests").
  - if a retry comes more than a day later -> keys may be removed once they are at least 24 hours old, after which a reused key starts a new request ("Idempotent requests").
- skip when: [inferred] Read-only requests, which are safe to repeat.
- story: [inferred] The failure this prevents: a request times out after the charge succeeded, the client retries with a new key, and the customer is charged twice.
- source: Stripe API reference, "Idempotent requests" [doc stripe-idempotency]
- evidence: "The idempotency layer compares incoming parameters to those of the original request and errors if they’re not the same"

### mail.sender-requirements
- phase: integrations
- ask: Will the product's email (sign-up confirmations, password resets, receipts, newsletters) reach inboxes: is the sending domain authenticated, and are complaint rates and unsubscribe handling within what the big mailbox providers require?
- drives: SPF, DKIM and DMARC records for the sending domain; From-domain alignment; one-click unsubscribe on marketing mail; monitoring the spam-complaint rate; checking that an email service provider authenticates your domain.
- branches:
  - if any mail goes to Gmail -> set up SPF or DKIM for the sending domain, and keep the spam rate reported in Postmaster Tools below 0.3% ("Email sender guidelines").
  - if you send more than 5,000 messages a day to Gmail accounts -> since 1 February 2024 you must also set up DMARC (its policy may be "none"), align the From domain with the SPF or DKIM domain, and support one-click unsubscribe on marketing and subscribed messages ("Requirements for sending 5,000 or more messages per day").
  - if a provider sends on your behalf -> verify that it authenticates your domain with SPF and DKIM ("Email sender guidelines").
  - if transactional and marketing mail share a domain -> [inferred] complaints about newsletters can hurt delivery of password resets; consider separate subdomains.
- skip when: [inferred] The product sends no email.
- story: Gmail's announced enforcement: from February 2024, senders above 5,000 messages a day that do not meet the requirements may see their delivery affected ("Requirements for sending 5,000 or more messages per day").
- source: Google Workspace Admin Help, "Email sender guidelines", section "Requirements for sending 5,000 or more messages per day" [doc google-senders]
- evidence: "Keep spam rates reported in Postmaster Tools below 0.3%."

### mail.marketing-consent
- phase: integrations
- ask: Before the product sends marketing email (launch news, offers, newsletters), does it have the consent the recipients' country requires, does every message identify itself, carry an opt-out and the sender's postal address, and is each opt-out honoured within the deadline?
- drives: Consent capture at sign-up (a separate, unticked choice where consent is required); a suppression list checked before every send; footers with an opt-out link and a postal address; separating receipts and account notices from marketing.
- branches:
  - if recipients are individuals in the UK -> do not send marketing email unless they have previously consented, except under the soft opt-in: you got their address while selling, or negotiating to sell, them a product or service; you market only your own similar products and services; and you offered a simple, free way to refuse when collecting the address and in every message since (mail-pecr22).
  - if recipients are in the US -> CAN-SPAM does not require prior consent, but every commercial message must identify itself as an advertisement (unless the recipient gave prior affirmative consent), say how to opt out, and include a valid physical postal address (mail-canspam, 7704(a)(5)).
  - if someone opts out in the US -> the opt-out address or mechanism must keep working for at least 30 days after the message is sent, and no commercial email covered by the request may be sent more than 10 business days after receiving it (mail-canspam, 7704(a)(3)–(4)).
  - if a message mixes a receipt or account notice with promotion -> under the FTC's rule it counts as commercial if a reader of the subject line would likely conclude it advertises, among other tests; headers must not be materially false or misleading even in purely transactional messages (mail-cfr316; mail-canspam, 7704(a)(1)).
  - if you send through an email service or agency -> [inferred] the duties stay with you; check that its suppression list, footers and consent records meet the rules above.
  - for deliverability (authentication, Gmail's one-click unsubscribe) -> see mail.sender-requirements.
- skip when: [inferred] The product sends only receipts, password resets and account notices, with no promotional content.
- story: The UK rule's soft opt-in is narrow: the address must have come from a sale or negotiation for a sale, and the marketing must be for your own similar products, so a sign-up list for a free waitlist does not clearly qualify (mail-pecr22). [inferred: the waitlist example]
- source: 15 U.S.C. 7704 (CAN-SPAM Act), Cornell LII [doc mail-canspam]
- evidence: "remains capable of receiving such messages or communications for no less than 30 days after the transmission of the original message"

### pay.card-data-scope
- phase: security
- ask: Where do customers type their card numbers: into fields served by the payment provider (a hosted page, an embedded iframe, the provider's mobile components), or into a form or API call that passes through your own code; and which PCI self-assessment does that choice commit you to every year?
- drives: The payment integration (hosted checkout, embedded provider fields, your own form, raw card numbers through the API); the yearly self-assessment questionnaire (SAQ) and its length; HTTPS on payment pages; control of scripts on any page that hosts the payment fields; whether staff ever key in cards by hand.
- branches:
  - if card fields come from the provider (Stripe Checkout or Elements in an iframe from its domain, or its official mobile components) -> card details never touch your servers and the simplest questionnaire, SAQ A, applies (pay-stripe-pci-guide).
  - if your own page's form collects the card and a script passes it on (Stripe.js v2) -> SAQ A-EP, every year (pay-stripe-pci-guide).
  - if your servers send card numbers to the provider's API -> you handle the data and must prove compliance yearly with SAQ D, the most demanding questionnaire; the provider's own advice is to move to its hosted fields or client-side tokenisation (pay-stripe-pci-guide).
  - if staff type cards into the provider's dashboard -> that is for exceptional cases only and needs SAQ C-VT (pay-stripe-pci-guide).
  - if you qualify for SAQ A on the web -> since 31 March 2025 the questionnaire drops the payment-page script requirements (6.4.3 and 11.6.1) but adds an eligibility condition: you confirm your site is not susceptible to attacks from scripts that could affect your e-commerce systems; the underlying requirements are not removed (pay-pcissc-saqa-2025).
  - in every case -> serve payment pages over TLS 1.2 or later, and attest compliance every year; the provider's certification does not cover your side (pay-stripe-security-guide).
  - if the page that embeds the payment fields loads third-party scripts (analytics, chat widgets, tag managers) -> [inferred] each one is a way to tamper with the page; keep the payment page's scripts few and reviewed, and use a Content Security Policy.
- skip when: [inferred] Payments go entirely through a hosted page on the provider's domain, or a merchant-of-record service sells on your behalf; the yearly attestation still applies to the first.
- story: The PCI Council's January 2025 change came "in response to stakeholder feedback regarding the complexity" of the new payment-page script requirements, and it changed only how SAQ A merchants report, not what PCI DSS requires (pay-pcissc-saqa-2025).
- source: Stripe, "A guide to PCI compliance", integration table (Checkout or Elements: SAQ A; Direct API: SAQ D) [doc pay-stripe-pci-guide]
- evidence: "your customers’ card information never touches your servers"

### pay.sending-webhooks
- phase: security
- ask: If the product sends webhooks to its customers' URLs, how does a receiver know a message is genuine and new, what happens when their endpoint is down for a day, and what stops a customer from entering a URL that points into your own network?
- drives: The signature scheme and per-endpoint secrets; message IDs that stay the same across retries; a retry schedule and when to disable an endpoint; timeouts; which events each endpoint subscribes to; a sending path that cannot reach internal addresses.
- branches:
  - if you sign messages -> sign the message ID, the timestamp and the body together; the Standard Webhooks headers are webhook-id, webhook-timestamp and webhook-signature, with HMAC-SHA256 (secrets prefixed whsec_) or ed25519 (webhooks-standard, "Specification").
  - if you use shared secrets -> make each endpoint's secret unique; reusing keys across customers is a security problem (webhooks-standard, "Specification").
  - if a secret must change -> send signatures from the old and new secret side by side for a while, space-separated in one header, so receivers never miss a message (webhooks-standard, "Specification").
  - if a delivery fails -> retry with exponential backoff and jitter over several days (the example schedule runs about 75 hours); count only 2xx as success; on 410 Gone disable the endpoint; on 429, 502 or 504 slow down; after long failure, disable the endpoint and tell the customer by email (webhooks-standard, "Specification").
  - if receivers might process a message twice -> keep the webhook-id the same on every retry so it can serve as their idempotency key, and tell them to reject old timestamps to stop replays (webhooks-standard, "Specification").
  - if customers can enter any URL -> you cannot allowlist destinations, so after resolving the name, refuse loopback, link-local, private and other special addresses, connect only to the address you checked (a second lookup can be rebound to an internal one), and do not follow redirects (webhooks-owasp-ssrf, "Cases").
  - in every case -> send webhooks through a proxy that filters internal addresses, from workers in a subnet that cannot reach internal services; on AWS also require IMDSv2 so the metadata service is harder to reach (webhooks-standard, "Specification"; webhooks-owasp-ssrf, "IMDSv2 in AWS").
- skip when: [inferred] The product sends no outbound calls to URLs that customers control.
- story: The specification's own warning: webhook systems are especially exposed to server-side request forgery because customers choose the URLs, so an attacker can make your server read cloud metadata such as credentials or post to internal services not meant to be reachable (webhooks-standard, "Specification").
- source: Standard Webhooks specification, section "Specification" (Server side request forgery) [doc webhooks-standard]
- evidence: "Webhooks implementations are especially vulnerable to SSRF as they let their consumers (customers) add any URLs they want"

### pay.money-amounts
- phase: data
- ask: How are amounts of money stored, computed and sent: as integers in each currency's smallest unit, as exact decimals, or as floating-point numbers; is the currency stored next to every amount; and which currencies break the "two decimal places" assumption?
- drives: Column types for prices, balances and totals; the currency code stored with each amount; conversion between display amounts and API amounts per currency; rounding rules and where rounding happens; minimum charge amounts; tests with zero-decimal currencies.
- branches:
  - if amounts are floats (float, double, real) -> they are inexact: in binary floating point 1.1 + 2.2 displays as 3.3000000000000003, and small differences accumulate and break equality checks; use exact types (money-py-decimal; money-pg-numeric).
  - if amounts live in PostgreSQL -> use numeric, which the documentation especially recommends for monetary amounts and other quantities where exactness is required (it is slower than integers or floats), or integers counted in minor units; avoid the money type, whose fractional precision comes from the database's lc_monetary setting, so loading its data into a database with a different setting might not work (money-pg-numeric; money-pg-money).
  - if amounts are computed in code -> use a decimal type and round explicitly to the currency's places: Python's decimal keeps significance (1.30 + 1.20 is 2.50), offers named rounding modes and quantize() for rounding to a fixed number of places (money-py-decimal).
  - if amounts go to Stripe -> send integers in the currency's minor unit: 1000 charges 10 USD, but 10 charges 10 JPY, because zero-decimal currencies have no minor unit (money-stripe-currencies).
  - if the product handles ISK or UGX -> they became zero-decimal, but for backward compatibility Stripe still wants them as two-decimal values ending in 00 (500 charges 5 ISK); HUF and TWD payouts must be divisible by 100 (money-stripe-currencies).
  - if prices can be small -> charges below a minimum (0.50 USD, with a minimum per currency) are refused so the fee does not exceed the charge; subscriptions may still charge zero for coupons and trials (money-stripe-currencies).
  - if one table holds several currencies -> [inferred] store the ISO currency code beside every amount and never add amounts of different currencies; convert at a recorded rate.
- skip when: [inferred] The product never handles money directly (prices live only in the payment provider's hosted checkout).
- story: The Python documentation's own illustration: in binary floating point, 0.1 + 0.1 + 0.1 - 0.3 comes out as 5.5511151231257827e-017 rather than zero, which is why decimal is preferred in accounting applications with strict equality invariants (money-py-decimal).
- source: Stripe Docs, "Supported currencies" [doc money-stripe-currencies]
- evidence: "For the following zero-decimal currencies, the charge and the amount are the same, without requiring multiplication."

### pay.recurring-consent-and-cancel
- phase: integrations
- ask: If customers are charged again automatically (a subscription, a renewal, a trial that converts), are the terms shown before the payment details are taken, is the customer's express consent recorded before the first charge, and can they stop the charges as simply as they started them, including, for consumers in Germany, through the cancellation button the law prescribes?
- drives: The checkout page and its disclosures; a consent record per subscription; the cancel flow and its confirmation message; which countries' consumer rules the product sells under; what the billing provider's hosted pages already do.
- branches:
  - if US consumers subscribe online -> ROSCA makes the charge unlawful unless the seller clearly and conspicuously discloses all material terms before obtaining billing information, obtains express informed consent before charging, and provides simple mechanisms to stop recurring charges (sub-rosca).
  - if you were relying on the FTC's 2024 "click to cancel" rule -> the Eighth Circuit vacated it in full on 8 July 2025, because the FTC did not issue a preliminary regulatory analysis after an administrative law judge found the rule would meet the $100 million impact threshold; the FTC restored the rule's earlier text effective 12 February 2026 (sub-ca8-negopt; sub-ftc-recodify-2026).
  - if you want to know what comes next federally -> the FTC opened a new rulemaking with an advance notice on 13 March 2026 (comments closed 13 April 2026); it says the restored 1973 rule applies only to prenotification plans and does not reach most modern negative option marketing, and that ROSCA is the only federal law primarily designed for it; a Federal Register search on 5 December 2026 found no proposed rule since (sub-ftc-anprm-2026).
  - if consumers in Germany can sign a paid ongoing contract on your website -> provide a permanently available cancellation button labelled "Verträge hier kündigen" (or an equally clear wording) that leads straight to a confirmation page asking for the kind of cancellation, identification, the contract, the end date and where to send the confirmation, with a button labelled "jetzt kündigen"; confirm the cancellation immediately in text form with its date and time (sub-bgb-312k).
  - if the German button is missing -> the consumer may cancel at any time without notice period (sub-bgb-312k).
  - if you sell to Californians -> [inferred] check the state's Automatic Renewal Law before launch; its official text refused a plain fetch, so this card does not state its terms.
- skip when: [inferred] One-off purchases with no automatic repeat charge; business-to-business contracts still need the terms disclosed, but the consumer rules above do not apply as written.
- story: The FTC's 2024 amendments, meant to make cancelling as easy as signing up, were vacated in full on procedure, not on substance; the court wrote that it did "not endorse the use of unfair and deceptive practices in negative option marketing", and ROSCA's three duties never stopped applying (sub-ca8-negopt; sub-rosca).
- source: 15 U.S.C. 8403 (Restore Online Shoppers' Confidence Act), Cornell LII [doc sub-rosca]
- evidence: "provides simple mechanisms for a consumer to stop recurring charges from being placed on the consumer’s credit card, debit card, bank account, or other financial account"

### pay.tax-on-digital-sales
- phase: integrations
- ask: If the product sells software or digital services to private consumers in other countries (the EU, the UK), who charges and pays their VAT: you, registered there, or a platform that sells on your behalf; and does checkout capture what is needed to show where each consumer lives?
- drives: Selling directly or through a platform, app store or reseller; VAT registration (the EU's One Stop Shop non-Union scheme, UK VAT); quarterly returns; location evidence captured at checkout; how business customers' VAT numbers are collected.
- branches:
  - if you are established outside the EU and supply services to consumers in the EU -> you can register for the One Stop Shop's non-Union scheme, choosing any member state as your member state of identification, and declare your EU consumer sales there (vat-oss-register).
  - once registered in the non-Union scheme -> file a One Stop Shop VAT return for every calendar quarter by the end of the following month (30 April, 31 July, 31 October, 31 January), with a nil return for a quarter with no EU sales; the deadline does not move when it falls on a weekend or public holiday (vat-oss-declare).
  - if you sell digital services to UK consumers from outside the UK -> those supplies are liable to UK VAT and you need to register for UK VAT (vat-hmrc-digital).
  - if you sell through a third-party platform or marketplace -> in the UK the platform accounts for the VAT instead of you (vat-hmrc-digital); [inferred] for the EU, check the platform's terms for who is treated as the supplier before assuming the same.
  - if the customer says it is a business -> HMRC treats the sale as business-to-business when the customer gives a valid VAT registration number (or other evidence you choose to accept), and the customer then accounts for the VAT; otherwise charge the VAT due in the customer's country (vat-hmrc-digital).
  - at checkout -> keep two pieces of information showing where the consumer normally lives; HMRC suggests that small businesses ask for the billing address or the phone number's country and take the other piece from the payment provider (vat-hmrc-digital).
  - if a payment or billing provider offers to "handle tax" -> [inferred] find out whether it is the legal seller to your customers (then it accounts for the VAT) or only calculates the tax (then you still register and file).
- skip when: [inferred] Sales only to businesses, or only to consumers in your own country; the second still needs your own country's rules.
- story: HMRC's page, last updated 28 March 2022, still calls the EU scheme for non-EU sellers the "Non-Union VAT MOSS", while the European Commission's portal calls it the One Stop Shop's non-Union scheme; one authority's description of another's rules can lag, so read each authority's own page (vat-hmrc-digital; vat-oss-register).
- source: European Commission, VAT One Stop Shop, "Declare and pay" [doc vat-oss-declare]
- evidence: "The tax period is the calendar quarter for the non-Union and Union scheme and the calendar month for the import scheme."


### pay.connect-platform-liability
- phase: integrations
- ask: If the product takes payments on behalf of other businesses (a marketplace, or a platform that pays out to sellers, contractors or creators), who covers refunds, disputes and negative balances, the platform or each connected business, and does the way charges are created decide that?
- drives: The connected-account type or controller settings; the charge type (direct, destination, separate charges and transfers); how refunds treat the platform's fee and the money already transferred; when to claw back after a dispute; reserves for what the platform may lose.
- branches:
  - if connected accounts are Express or Custom -> the platform carries fraud and dispute liability; with Standard accounts it depends on the charge type: the connected account for direct charges, the platform for destination charges ("Connected account types").
  - if charges are destination charges -> the platform's balance pays the Stripe fees, refunds and chargebacks ("Create destination charges").
  - if a destination charge is refunded -> by default the connected account keeps the money already transferred and the platform covers the negative balance; reverse the transfer in the refund to pull it back ("Create destination charges", "Issue refunds").
  - if a direct charge is refunded -> the platform's application fee is not refunded automatically, and unless the platform refunds it (in proportion for a partial refund) the connected account loses that amount too ("Create direct charges", "Issue refunds").
  - if a destination charge is disputed -> Stripe debits the amount and the dispute fee from the platform; reverse the transfer at once if you accept the dispute, wait for the outcome if you challenge it, and do not reverse if you win ("Create destination charges", "Handle disputes").
  - if the connected account's balance goes negative -> Stripe tries to debit its bank account only when negative-balance debits are enabled for that account ("Create destination charges", "Handle disputes").
  - if you are building a new platform -> Stripe recommends choosing controller properties over the legacy account types ("Connected account types").
  - in every case -> [inferred] record the platform's exposure per charge in its own ledger (fee earned, amount at risk until the dispute window closes) and hold reserves against it.
- skip when: [inferred] The product never moves money for others: it charges only its own customers, or sends buyers to the seller's own payment page.
- story: [inferred] From the direct-charges rule: a platform takes a 10% application fee, refunds a customer in full and forgets the fee; the business that made the sale loses the platform's 10% as well as the sale.
- source: Stripe Docs, "Create destination charges" (also "Connected account types", doc stripe-connect-accounts, and "Create direct charges", doc stripe-direct-charges) [doc stripe-destination-charges]
- evidence: "Your account balance is debited for the cost of the Stripe fees, refunds, and chargebacks."
