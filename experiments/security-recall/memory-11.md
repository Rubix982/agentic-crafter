# R-108 · Third-party scripts, from memory

Written 2026-12-04 by Claude from memory, before fetching the source.

OWASP Third Party JavaScript Management Cheat Sheet
- TJ1 A third-party script runs with the page's full privileges: it can read the page, including form inputs, and send data anywhere; a compromise at the vendor compromises your page (as in card-skimming attacks).
- TJ2 Defences: Subresource Integrity (SRI) hashes for files that do not change; hosting a reviewed copy yourself; isolating widgets in sandboxed iframes; restricting sources with CSP; controlling what tags a tag manager may load; passing third parties only the data they need through a data layer.
- TJ3 SRI cannot be used for scripts the vendor changes often or generates dynamically, such as tag managers.
