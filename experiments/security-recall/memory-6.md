# R-102 · Content Security Policy, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Content Security Policy Cheat Sheet
- CP1 CSP is defence in depth against cross-site scripting and other injection; it does not replace output encoding and input handling.
- CP2 Deliver it as the Content-Security-Policy response header; the meta tag version cannot express some directives (frame-ancestors, reporting).
- CP3 A strict policy uses nonces or hashes for scripts with 'strict-dynamic', plus object-src 'none' and base-uri 'none'; allow-list policies (listing script domains) are often bypassable.
- CP4 Avoid 'unsafe-inline' and 'unsafe-eval'.
- CP5 Roll out with Content-Security-Policy-Report-Only first and collect violation reports before enforcing.
- CP6 frame-ancestors controls who may frame the page (clickjacking), superseding X-Frame-Options.
