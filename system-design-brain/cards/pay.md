# Payment events and email delivery (provider documentation)

Sources, fetched 2026-12-04, saved in the skill's sources/ folder; cited by page and section, no page numbers:
- doc stripe-webhooks: Stripe Docs, "Receive Stripe events in your webhook endpoint", https://docs.stripe.com/webhooks
- doc stripe-idempotency: Stripe API reference, "Idempotent requests", https://docs.stripe.com/api/idempotent_requests
- doc google-senders: Google Workspace Admin Help, "Email sender guidelines", https://support.google.com/a/answer/81126

General idempotency and retries are in the ddia.* and aip.* cards; secrets in websec.secrets-out-of-code.

### pay.webhook-events
- phase: integrations
- ask: When the payment provider calls your webhook, do you verify that the call is genuine, answer quickly, and stay correct if the same event arrives twice or events arrive out of order?
- drives: Signature verification on the raw request body; a fast 2xx response with the real work done afterwards; a table of processed event IDs; handlers that do not depend on event order; reconciliation for missed events.
- branches:
  - if events are trusted without checking the signature -> an attacker can send fake events that fulfil orders, grant access or change records; verify the Stripe-Signature header against the endpoint's signing secret before trusting any field ("Verify webhook signatures").
  - if a framework parses or reformats the body -> signature checks fail; verification needs the raw body ("Verify webhook signatures").
  - if the handler does slow work before replying -> it can time out and be retried; return a 2xx quickly, before complex logic ("Create a handler function").
  - if the same event can arrive twice -> record processed event IDs and skip ones already handled; occasionally two separate Event objects describe the same change, so also key on the object ID and event type ("Handle duplicate events").
  - if the code assumes events arrive in the order they happened -> Stripe does not guarantee order; do not depend on it, and do not use the created timestamp to order events ("Event ordering").
  - if the endpoint is down -> in live mode Stripe retries delivery for up to three days with exponential backoff; make sure handlers are safe to replay. ("Retry behavior")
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
