# R-056 · Payments webhooks, idempotency and email sender rules, from memory

Written 2026-12-04 by Claude. NOTE: written after a brief keyword scan of the
fetched Stripe webhooks page (signature verification, 2xx, retries for three
days were seen), so claims SW1–SW3 are not clean recall. The idempotency and
Google claims were written before reading those pages.

- SW1 Verify the Stripe-Signature header with the endpoint secret on the raw body. (seen)
- SW2 Return 2xx quickly, before slow work. (seen)
- SW3 Stripe retries for up to three days with exponential backoff. (seen)
- SW4 Events can arrive more than once and out of order; make handlers idempotent by recording processed event IDs.
- SI1 Idempotency keys: the server saves the result of the first request with a key, and returns the same result for retries with the same key; keys expire after 24 hours; use V4 UUIDs.
- SI2 A retry with the same key but different parameters is an error.
- GS1 Since February 2024, Gmail requires bulk senders (5,000+ messages a day) to authenticate with SPF, DKIM and DMARC, offer one-click unsubscribe, and keep spam rates below 0.3% (ideally below 0.1%).
- GS2 All senders need SPF or DKIM, valid forward and reverse DNS, and TLS.
