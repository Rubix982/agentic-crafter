# R-120 · Receiving webhooks (Stripe, GitHub), from memory

Written 2026-12-04 by Claude from memory, before fetching the sources.

Stripe documentation
- WH1 Verify the Stripe-Signature header with the endpoint's signing secret using the official library (constructEvent); the signature is computed over the raw request body, so the body must not be parsed or modified (e.g. by a JSON body parser) before verification.
- WH2 The signature includes a timestamp; the libraries reject events older than a tolerance (default 5 minutes) to prevent replay attacks.
- WH3 Return a 2xx status quickly, before complex logic that could time out; process events asynchronously (e.g. a queue).
- WH4 Endpoints may receive the same event more than once; make processing idempotent by logging processed event IDs.
- WH5 Stripe does not guarantee delivery in the order events were generated; do not depend on order, and fetch the current object from the API when needed.
- WH6 Only subscribe to the event types you need; Stripe retries failed deliveries with exponential backoff for up to three days in live mode.
- WH7 Exempt the webhook route from CSRF protection in frameworks; use HTTPS.

GitHub documentation
- WH8 Use a webhook secret and verify the X-Hub-Signature-256 header (HMAC SHA-256 of the payload) with a constant-time comparison.
- WH9 Respond within 10 seconds with a 2XX; GitHub terminates the connection otherwise; queue the work for later.
- WH10 Use the X-GitHub-Delivery header (a unique ID per delivery) to protect against replay / duplicates; check the event type and action before processing.
- WH11 GitHub does not automatically redeliver failed deliveries; you can redeliver manually or via the API.
- WH12 Subscribe to the minimum events; only accept from GitHub's IP addresses (meta API) as an optional extra.
