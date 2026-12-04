# R-109 · JWT verification (RFC 8725), from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

RFC 8725, JSON Web Token Best Current Practices (BCP 225, February 2020)
- JW1 Verifiers must not trust the token's own "alg" header to choose the algorithm; libraries must let the application specify the allowed algorithms, and "none" must be rejected unless the application intends unsecured tokens.
- JW2 Algorithm confusion: a public RSA key used as an HMAC secret lets an attacker forge tokens if the verifier lets the header choose between RSA and HMAC.
- JW3 Validate the issuer ("iss") and audience ("aud"), so a token minted for one service is not accepted by another.
- JW4 Use explicit typing ("typ") and mutually exclusive validation rules so one kind of JWT cannot be substituted for another.
- JW5 HMAC keys must have sufficient entropy; human-memorable passwords must not be used as keys.
- JW6 Validate all cryptographic operations, and use current algorithms (avoid RSA PKCS#1 v1.5 encryption).
