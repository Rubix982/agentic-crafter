# R-077 · Search indexing control, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Google Search Central
- RB1 robots.txt manages crawling, not indexing: a URL blocked by robots.txt can still be indexed (shown without a description) if other pages link to it.
- RB2 To keep a page out of results, use a noindex robots meta tag or X-Robots-Tag header, and do not block the page in robots.txt, or the crawler never sees the noindex.
- RB3 For private content, use password protection or other authentication; robots.txt is not a security mechanism.
- RB4 Google stopped honouring noindex rules inside robots.txt in 2019.
- RB5 The Google-Extended token in robots.txt controls whether content is used for Gemini models' training and grounding; it does not affect inclusion or ranking in Google Search.
