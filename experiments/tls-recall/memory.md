# R-060 · TLS certificates and HTTPS-only, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

CA/Browser Forum, Ballot SC-081 (passed April 2025)
- TL1 Maximum TLS certificate validity falls from 398 days to 200 days from 15 March 2026, 100 days from 15 March 2027, and 47 days from 15 March 2029.
- TL2 The period for reusing domain validation falls in step, to 10 days by 2029.

Let's Encrypt
- TL3 Stopped sending certificate expiration notification emails in 2025 (announced January 2025, ended June 2025).
- TL4 Will shorten its default certificate lifetime from 90 to 45 days, in stages, by 2028, with authorization reuse shrinking (to about 7 hours).
- TL5 Ended OCSP support in 2025 in favour of CRLs.

MDN, Strict-Transport-Security; hstspreload.org
- HS1 The header tells browsers to use only HTTPS for the host for max-age seconds; includeSubDomains extends it to subdomains.
- HS2 The first visit is unprotected unless the domain is on the browsers' preload list.
- HS3 Preload submission requires max-age of at least one year (31536000), includeSubDomains and the preload directive, and a redirect from HTTP to HTTPS; removal from the list is slow, so every subdomain must support HTTPS first.
