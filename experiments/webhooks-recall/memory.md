# R-076 · Sending webhooks, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Standard Webhooks specification
- SW1 Three headers: webhook-id, webhook-timestamp, webhook-signature; the signature is HMAC-SHA256 over "id.timestamp.payload", base64-encoded, prefixed with a version ("v1,"); secrets are prefixed "whsec_".
- SW2 Receivers should reject messages whose timestamp is too far from the current time (a tolerance such as five minutes) to prevent replay.
- SW3 The webhook-id is unique per message and stays the same on retries, so receivers can deduplicate.
- SW4 Senders retry failed deliveries with exponential backoff over a long period (days), treat any 2xx as success, and disable endpoints that keep failing, telling the customer.
- SW5 Several signatures can be sent at once, space-separated, to allow rotating secrets without downtime.

OWASP, Server-Side Request Forgery Prevention Cheat Sheet
- SF1 When the server fetches a URL a user supplied, validate the destination: block private and loopback ranges and the cloud metadata address (169.254.169.254); prefer an allowlist where possible.
- SF2 Resolve the name and check the resulting IP, because names can point to internal addresses, and beware DNS rebinding between check and use; do not follow redirects blindly.
