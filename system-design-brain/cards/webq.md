# Web product quality: field performance and accessibility (standards documents)

Sources, fetched 2026-12-04, saved in the skill's sources/ folder; cited by page and section:
- doc webdev-vitals: web.dev, "Web Vitals", https://web.dev/articles/vitals
- doc w3c-wcag22-new: W3C WAI, "What's New in WCAG 2.2" (updated 5 October 2023), https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- doc w3c-contrast: W3C, "Understanding Success Criterion 1.4.3: Contrast (Minimum)", https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- doc robots-intro, robots-noindex: Google Search Central, "Introduction to robots.txt" and "Block Search indexing with noindex"; doc robots-google-extended: Google crawling documentation, "Overview of the Google-Extended token" (added R-077)
- doc i18n-w3c-encoding, i18n-w3c-names: W3C Internationalization articles "Choosing & applying a character encoding" and "Personal names around the world"; doc i18n-cldr-plurals: Unicode CLDR, "Plural Rules"; fetched 2026-12-04 (added R-085)
- Added R-175, fetched 2026-12-05, cited as whole documents: doc eaa-ie-si636: Ireland, S.I. No. 636 of 2023, "European Union (Accessibility Requirements of Products and Services) Regulations 2023", which transpose Directive (EU) 2019/882, from the Irish Statute Book; doc eaa-ec: European Commission, "European Accessibility Act". EUR-Lex refused a plain fetch of the directive (an empty 202), so an official transposition stands in for its text; other member states' laws may differ in detail.

Server-side latency is in hpm.measure-response-time and the sre.* cards; round trips in kurose.round-trips.

### webq.core-web-vitals
- phase: what-working-means
- ask: How fast does the main content appear, how quickly does the page respond to a tap or click, and how much does the layout jump, for most real users on mobile as well as desktop?
- drives: Field measurement of Largest Contentful Paint, Interaction to Next Paint and Cumulative Layout Shift; judging at the 75th percentile, mobile and desktop separately; image sizing, script weight and layout reservation in the front end.
- branches:
  - if you need targets -> good is LCP within 2.5 seconds of the page starting to load, INP of 200 milliseconds or less, and CLS of 0.1 or less ("Core Web Vitals").
  - if you judge by averages or by your own fast machine -> measure the 75th percentile of real page loads, segmented by mobile and desktop; a page passes only if it meets all three targets at that percentile ("Core Web Vitals").
  - if lab scores look good but users complain -> lab and field data differ; trust field measurement for the verdict and use lab tools to debug ("Lab tools to measure Core Web Vitals").
  - if a metric is retired -> stable metrics can be replaced, as INP replaced First Input Delay; check the current set before setting targets ("Lifecycle"). 
- skip when: [inferred] Internal tools with a handful of users on fixed hardware.
- story: INP was promoted from experimental to pending and then replaced First Input Delay as the responsiveness metric, an example of a "stable" metric being retired ("Lifecycle").
- source: web.dev, "Web Vitals", section "Core Web Vitals" (also "Lifecycle", "Lab tools to measure Core Web Vitals") [doc webdev-vitals]
- evidence: "a good threshold to measure is the 75th percentile of page loads, segmented across mobile and desktop devices"

### webq.accessibility-baseline
- phase: what-working-means
- ask: Can someone using only a keyboard, a screen magnifier or low vision use every function, and does the product meet the WCAG 2.2 AA criteria that most accessibility laws point to? [inferred: the legal reference is not in these sources; for the EU law and who it covers, see webq.eu-accessibility-act]
- drives: Text contrast; target sizes for touch and pointer; visible, unobscured keyboard focus; alternatives to dragging; login that does not depend on memory puzzles; which WCAG version and level you test against.
- branches:
  - if text colour is chosen by eye -> check contrast: at least 4.5:1 for normal text and 3:1 for large text at level AA (w3c-contrast, "Success Criterion 1.4.3").
  - if buttons and links are small or crowded -> WCAG 2.2 requires pointer targets of at least 24 by 24 CSS pixels at AA, or enough spacing around smaller ones (w3c-wcag22-new, "2.5.8 Target Size (Minimum)").
  - if an action needs dragging (reordering, sliders) -> provide a simple pointer alternative ("2.5.7 Dragging Movements").
  - if sticky headers or chat widgets can cover the focused element -> keep focus at least partly visible ("2.4.11 Focus Not Obscured (Minimum)").
  - if login asks users to solve a puzzle or recall information -> 2.2 adds Accessible Authentication (Minimum) at AA ("Changes from WCAG 2.1 to WCAG 2.2").
  - if you test against WCAG 2.1 -> 2.2 keeps the 2.0 and 2.1 criteria except 4.1.1 Parsing, which is obsolete and removed ("Changes from WCAG 2.1 to WCAG 2.2").
- skip when: [inferred] Never for a public product; the depth of testing scales with the audience.
- story: WCAG 2.2 became a W3C Recommendation on 5 October 2023 and the page lists nine new success criteria, including target size and accessible authentication (w3c-wcag22-new).
- source: W3C WAI, "What's New in WCAG 2.2", section "Changes from WCAG 2.1 to WCAG 2.2" (also Understanding 1.4.3) [doc w3c-wcag22-new]
- evidence: "The size of the target for pointer inputs is at least 24 by 24 CSS pixels"

### webq.eu-accessibility-act
- phase: what-working-means
- ask: Does the product fall under the European Accessibility Act (it sells to consumers in the EU through a website or app, or is one of the listed products and services), and if so, is the company a microenterprise exempt from the service requirements, or must the service meet them and publish how it does?
- drives: Whether the accessibility work in webq.accessibility-baseline is a legal duty or a choice; an accessibility statement published with the service; a recorded assessment if a requirement is claimed to be a disproportionate burden; when growth ends the exemption.
- branches:
  - if consumers can conclude a contract on your website or app -> that is an e-commerce service in the Act's sense ("services provided at a distance, through websites and mobile device-based services by electronic means and at the individual request of a consumer with a view to concluding a consumer contract"); consumer banking, e-books and dedicated software, electronic communications, access to audiovisual media and elements of passenger transport services are also covered (eaa-ie-si636; eaa-ec).
  - if the company employs fewer than 10 people and its annual turnover or annual balance sheet total does not exceed €2 million -> it is a microenterprise, and the service accessibility requirements and service-provider obligations do not apply to a service it provides (eaa-ie-si636, Regulations 2 and 5(4)).
  - if the service is covered and the company is not a microenterprise -> design and provide it to the accessibility requirements; before providing it, prepare information explaining how it meets them, publish it in writing and orally in an accessible way, keep it for as long as the service runs, and keep the service conforming as it changes (eaa-ie-si636, Regulation 14).
  - if meeting a requirement would fundamentally alter the service or be a disproportionate burden -> that exception holds only after a documented assessment against the listed criteria, which is renewed and given to the authority on request (eaa-ie-si636, Regulation 15).
  - if the service started before 28 June 2025 -> it may keep using products it lawfully used before then until 28 June 2030, and service contracts agreed before 28 June 2025 may continue unchanged until they expire, for no more than five years (eaa-ie-si636, Regulation 38).
  - if you sell into several member states -> [inferred] each member state transposed the directive into its own law; read the law of each market, since this card quotes Ireland's.
- skip when: [inferred] No consumers in the EU, or a business-to-business product; the WCAG work in webq.accessibility-baseline still serves users either way.
- story: Ireland's regulations came into operation on 28 June 2025, and they leave out of scope some website content published before that date, such as pre-recorded time-based media and office file formats (eaa-ie-si636, Regulations 1 and 3).
- source: Ireland, S.I. No. 636 of 2023, European Union (Accessibility Requirements of Products and Services) Regulations 2023 [doc eaa-ie-si636]
- evidence: "Paragraph (3) and Regulation 14 shall not apply to a service provided by a microenterprise."

### webq.indexing-control
- phase: operate
- ask: For each kind of page (staging and preview sites, logged-in pages, private share links, public marketing and docs), what keeps it out of search results or in them, and has anyone checked that the mechanism chosen actually does that?
- drives: Authentication on staging and preview environments; noindex meta tags or X-Robots-Tag headers on pages that are public but should not be listed; what robots.txt is used for (crawl load, not secrecy); whether the product's content may be used to train or ground AI models.
- branches:
  - if a page must stay out of Google -> use noindex or put it behind a password; robots.txt "is not a mechanism for keeping a web page out of Google" (robots-intro).
  - if a URL is disallowed in robots.txt but linked from elsewhere -> it can still be indexed, shown with its address and anchor text, without being crawled (robots-intro).
  - if you add noindex -> the page must not also be blocked by robots.txt and must be reachable by the crawler; otherwise the crawler never sees the rule and the page can still appear (robots-noindex).
  - if you planned to put noindex in robots.txt -> Google does not support it; use the meta tag or the HTTP header (robots-noindex).
  - if content is private (customer data, share links, staging) -> [inferred] require authentication; indexing rules are requests to well-behaved crawlers, not access control, and robots.txt is itself public.
  - if you want to keep content out of Google's AI model training and grounding -> the Google-Extended token in robots.txt does that for Google's generative AI products outside Search; it does not affect inclusion or ranking in Google Search, and grounding in AI Overviews and AI Mode is controlled in Search Console instead (robots-google-extended).
- skip when: [inferred] An internal tool on a private network with no public URLs.
- story: Google's own warning that a page disallowed in robots.txt can still be indexed when other sites link to it, (robots-intro); [inferred example] a "hidden" staging URL shared once in a public issue or chat can surface in results with no content but its address.
- source: Google Search Central, "Introduction to robots.txt" [doc robots-intro]
- evidence: "it is not a mechanism for keeping a web page out of Google"

### webq.text-for-many-languages
- phase: data
- ask: Will the product store and show text in any language, accept people's names as they actually write them, and phrase counts correctly in languages with more than two plural forms; or is it built around English and adjusted later?
- drives: The character encoding everywhere (database, files, APIs, pages); name fields and their lengths; how messages with numbers are written and translated; column sizes in bytes versus characters.
- branches:
  - in every case -> "Choose UTF-8 for all content" and convert legacy encodings to it; declaring an encoding does not change the bytes, so the text must actually be saved in it, and every part of the system must agree (i18n-w3c-encoding).
  - if the form asks for first and last name -> ask first whether you need separate fields at all; a single full-name field is simpler and fits more people (i18n-w3c-names).
  - if you must split names -> avoid the labels "first name" and "last name" in forms that are not localised; use "family name" and "other/given names", since many people write the family name first (Chinese, for example), Spanish speakers commonly have two family names, and Icelanders have patronymics instead of family names (i18n-w3c-names).
  - if you want to address the person -> ask separately what they would like to be called, rather than guessing from a name part; not everyone welcomes a stranger using their given name (i18n-w3c-names).
  - if you size fields -> make them long, avoid limiting name length in the database, and count bytes: a four-character Japanese name needs about 12 bytes in UTF-8, not 4 (i18n-w3c-names).
  - if messages contain counts ("1 file", "5 files") -> do not assume one/other; CLDR defines the categories zero, one, two, few, many and other, decided by how a sentence must change as the number changes, and some languages need separate forms for fractions (i18n-cldr-plurals). [inferred] Use a message-formatting library that reads CLDR plural rules instead of "file(s)" or concatenated fragments.
- skip when: [inferred] A product deliberately limited to one language and market; even then, store UTF-8 and use a full-name field, because users' names come from everywhere.
- story: W3C's example of a name that breaks first/last forms: in Björk Guðmundsdóttir, Guðmundsdóttir means "daughter of Guðmundur"; Icelanders are called by their given name, and Iceland's telephone directories are sorted by given name (i18n-w3c-names).
- source: W3C Internationalization, "Personal names around the world" [doc i18n-w3c-names]
- evidence: "do not assume that a four-character Japanese name in UTF-8 will fit in four bytes"
