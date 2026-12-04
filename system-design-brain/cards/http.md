# HTTP caching: what a shared cache may store

Sources, fetched 2026-12-04, cited as whole documents:
- http-rfc9111: IETF RFC 9111, "HTTP Caching" (June 2022), the standard.
- http-mdn-caching: MDN Web Docs, "HTTP caching" guide.
- http-steam-2015: Valve, "Update on Christmas Issues", Steam news (December 2015).

Where a CDN pays off is in sdi.cdn-cost and sdi.static-files-far-users; server-side caches in the bl-caching cards.

### http.personal-responses-not-shared
- phase: security
- ask: For every response that depends on who is asking (account pages, carts, dashboards, API answers for a logged-in user), what stops a CDN or other shared cache from storing it and handing it to the next visitor; and who reviews cache rules when they are changed in a hurry?
- drives: Cache-Control on personalised responses (private or no-store); CDN rules that bypass the cache for logged-in traffic; review of cache configuration changes, especially during an attack or a traffic spike; tests that request a personal page twice as two different users.
- branches:
  - if a response is personalised -> send `Cache-Control: private` (or `no-store` for sensitive data): private means a shared cache must not store it, while the user's own browser may (http-rfc9111, section 5.2.2.7; http-mdn-caching).
  - if you rely on cookies to mark responses as personal -> they do not: a cookie alone does not make a response private, and using Cookie in Vary instead of `private` is the wrong tool (http-mdn-caching).
  - if a response has no Cache-Control at all -> caches may still store and reuse it by heuristic, about 10% of the time since it was last modified; send explicit directives on every dynamic response (http-rfc9111, section 4.2.2; http-mdn-caching).
  - if requests carry an Authorization header -> shared caches will not reuse the response unless it says `public`, `s-maxage` or `must-revalidate`, so adding `public` "to be safe" can make personal responses shareable (http-rfc9111, section 3.5; http-mdn-caching).
  - if cache rules are changed during an incident -> the change is a deploy; review it and test a logged-in page before and after. [inferred from the Steam case]
- skip when: [inferred] No shared cache anywhere in the path and no plan to add one; still set the headers, because a CDN added later inherits whatever the app sends.
- story: Steam, Christmas Day 2015: under a denial-of-service attack, a second caching configuration deployed by its caching partner cached traffic for logged-in users; for about 90 minutes store pages for about 34,000 users, some with billing addresses, purchase history and partial card numbers, could be served to other users (http-steam-2015).
- source: Valve, "Update on Christmas Issues" (Steam news, December 2015) [doc http-steam-2015]
- evidence: "a second caching configuration was deployed that incorrectly cached web traffic for authenticated users"

### http.versioned-static-assets
- phase: operate
- ask: Which files can be cached for a year because their URL changes whenever their content does, and which (the HTML pages that reference them) must be checked with the server on every use?
- drives: Content hashes or version numbers in asset file names (most bundlers do this); `max-age=31536000, immutable` on those assets; `no-cache` with ETag or Last-Modified on HTML; what happens when a bad file was cached for a long time.
- branches:
  - if a file's URL includes its version or hash -> cache it for a year with `immutable`, so reloads do not even revalidate it (http-mdn-caching).
  - if it is the HTML page itself -> its URL cannot change, so serve it with `no-cache` plus ETag or Last-Modified: the browser stores it but checks with the server before each use, and new asset versions are picked up (http-mdn-caching).
  - if you want "always fresh" -> use `no-cache`, not `no-store`: `no-cache` still stores and revalidates, while `no-store` forbids storing any part of the response (http-rfc9111, sections 5.2.2.4 and 5.2.2.5).
  - if a file without a versioned URL was served with a long max-age -> there is no way to delete it from intermediate caches, and Clear-Site-Data clears only browser caches; plan the URL scheme before setting long lifetimes (http-mdn-caching).
  - if the CDN needs a different lifetime from browsers -> use `s-maxage`, which overrides max-age only for shared caches (http-rfc9111, section 5.2.2.10).
- skip when: [inferred] Internal tools with a handful of users, where a hard refresh is an acceptable fix.
- story: MDN's example: a page loading `bundle.v123.js` cannot show new content if the HTML itself is cached, which is why the HTML gets `no-cache` and the bundle a one-year lifetime (http-mdn-caching).
- source: MDN Web Docs, "HTTP caching", sections "Main resources" and "Deleting stored responses" [doc http-mdn-caching]
- evidence: "There is no way to delete responses on an intermediate server that have been stored with a long max-age."
