# R-083 · Issuing API keys, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

GitHub, "Behind GitHub's new authentication token formats" (2021)
- AK1 Tokens got identifiable prefixes (ghp_ for personal access tokens, gho_ OAuth, ghu_ user-to-server, ghs_ server-to-server, ghr_ refresh), an underscore so a double-click selects the whole token, and a 32-bit CRC checksum so scanners can reject random strings without a database lookup.
- AK2 The prefix and checksum make leaked tokens detectable by secret scanning with very few false positives.

GitHub Docs, secret scanning partner program
- AK3 Service providers register their token formats (regular expressions) and an endpoint; when GitHub finds a match in a public repository it sends it to the provider, who can revoke the key and notify the customer.

OWASP API Security Top 10 2023, API2 Broken Authentication
- AK4 Problems include weak or unthrottled authentication endpoints (credential stuffing, brute force), sending tokens or passwords in the URL, accepting unsigned or weakly signed JWTs, not validating token expiry, and using API keys to authenticate users when they are meant for clients.
