# R-085 · Text for many languages, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

W3C Internationalization, "Choosing & applying a character encoding"
- IN1 Use UTF-8 for all content and declare it; convert legacy encodings to UTF-8.

W3C Internationalization, "Personal names around the world"
- IN2 Many names do not split into given and family name in that order: family names come first in Chinese, Japanese, Korean and Hungarian; some people have a single name (common in Indonesia); some names have several family names (Spanish and Portuguese); Icelandic names use patronymics.
- IN3 Advice: consider a single full-name field, plus a separate field for what the person wants to be called; do not assume the name fits a short length or a narrow character set; allow people to enter their name as they write it.

Unicode CLDR, plural rules
- IN4 Languages use up to six plural categories: zero, one, two, few, many, other. English uses one and other; Arabic uses all six; Russian and Polish use one, few, many, other; Japanese and Chinese use only other.
- IN5 Messages should be built with plural-aware formatting (ICU MessageFormat) rather than string concatenation or "(s)".
