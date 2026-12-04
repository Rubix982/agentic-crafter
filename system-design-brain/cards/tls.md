# TLS certificates and HTTPS-only

Sources, fetched 2026-12-04, cited as whole documents:
- tls-cabf-sc081: CA/Browser Forum, Ballot SC-081v3, "Introduce Schedule of Reducing Validity and Data Reuse Periods" (vote ended 11 April 2025).
- tls-le-45: Let's Encrypt, "Decreasing Certificate Lifetimes to 45 Days" (2 December 2025).
- tls-le-64: Let's Encrypt, "64-Day Certificate Lifetimes Coming Feb 2027" (7 October 2026).
- tls-le-email: Let's Encrypt, "Expiration Notification Service Has Ended" (26 June 2025).
- tls-mdn-hsts: MDN Web Docs, "Strict-Transport-Security" header reference.
- tls-hsts-preload: hstspreload.org, the HSTS preload list submission site.

Secrets and keys in general are in websec.secrets-out-of-code; two-factor on the accounts that control domains is in pcs.mfa-for-privileged-access.

### tls.automate-certificate-renewal
- phase: operate
- ask: How does each TLS certificate get renewed (by hand, by a cron job fixed at so many days before expiry, or by an ACME client that asks the certificate authority when to renew), and what tells you before one expires?
- drives: Which component holds each certificate (CDN, platform, load balancer, your own server); the ACME client and whether it supports ACME Renewal Information (ARI); the renewal point as a share of lifetime rather than a fixed day count; expiry monitoring that does not depend on the certificate authority; a staging test before each lifetime change.
- branches:
  - if you assume certificates last about a year -> they no longer do: the CA/Browser Forum voted in April 2025 (25 of 30 certificate issuers voting yes) to cut the maximum from 398 days to 47 days in steps from March 2026 to March 2029, and the reuse of domain validation from 398 days to 10 days (tls-cabf-sc081).
  - if you use Let's Encrypt -> its default certificates go from 90 to 64 days on 10 February 2027 and to 45 days on 16 February 2028, and the time a domain validation can be reused falls from 30 days to 10 days, then to 7 hours (tls-le-45; tls-le-64).
  - if renewal is hard-coded to a number of days before expiry -> renew at about two-thirds of the lifetime instead, and search cron jobs, scripts and runbooks for numbers such as 83, 80 or 60 (tls-le-64).
  - if the client supports ARI -> turn it on, so the certificate authority tells the client when to renew (tls-le-45; tls-le-64).
  - if you relied on Let's Encrypt's expiry emails -> they ended on 4 June 2025; use an independent expiry monitor (tls-le-email).
  - if a managed platform or CDN terminates TLS for you -> [inferred] it renews its own certificates; check custom domains and any certificate you uploaded yourself, which it cannot renew.
- skip when: Never for a public product; the only choice is who automates it.
- story: Let's Encrypt ended expiry emails because most subscribers had automated renewal and keeping millions of email addresses tied to issuance records was a privacy cost; its advice is a third-party monitor (tls-le-email).
- source: Let's Encrypt, "64-Day Certificate Lifetimes Coming Feb 2027" (7 October 2026) [doc tls-le-64]
- evidence: "Grep for common hardcoded numbers like 83, 80 or 60 in cron jobs, wrapper scripts and runbooks if you’re not sure."

### tls.https-only
- phase: security
- ask: Does every host serve only HTTPS, redirect plain HTTP, and send Strict-Transport-Security so browsers stop trying HTTP; and has every subdomain, including internal ones, been checked before the policy is widened to cover them?
- drives: The HTTP-to-HTTPS redirect; the Strict-Transport-Security header and its max-age; whether includeSubDomains is set; whether to submit the domain to the preload list (usually not).
- branches:
  - if the site serves HTTPS -> send Strict-Transport-Security on HTTPS responses; max-age is how many seconds the browser remembers to use only HTTPS for the host (tls-mdn-hsts).
  - if you add includeSubDomains -> the policy covers every subdomain, including internal ones that are not publicly reachable; check each one serves HTTPS first (tls-mdn-hsts; tls-hsts-preload).
  - if you worry about the very first visit -> the browser cannot know the policy before it has connected once; the preload list closes that gap, but major browsers now upgrade navigations to HTTPS by themselves, so the preload list's own maintainers write that HSTS is recommended and preloading is not (tls-hsts-preload).
  - if you still preload -> the requirements are a valid certificate, a redirect from HTTP on the same host, HTTPS on all subdomains, max-age of at least 31536000 seconds (one year), includeSubDomains and preload; removal is slow and painful (tls-hsts-preload).
- skip when: [inferred] Never for public web products; internal hosts reached only by machines can rely on their clients' TLS settings.
- story: hstspreload.org warns that some operators tried the preload directive and found themselves on the list without realising that some of their subdomains could not support HTTPS (tls-hsts-preload).
- source: hstspreload.org, sections on preloading and submission requirements [doc tls-hsts-preload]
- evidence: "While HSTS is recommended, HSTS preloading is not recommended."
