# R-065 · Card-payment scope (PCI DSS), from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Stripe, integration security guide
- PC1 With Checkout, Elements or the mobile SDKs, card details go straight to Stripe and the merchant can validate with the simplest questionnaire (SAQ A for hosted or embedded fields); sending raw card numbers through your own servers puts you in SAQ D.
- PC2 Pages that collect payment details must be served over HTTPS (TLS 1.2 or later).
- PC3 Every merchant must validate PCI compliance each year; Stripe helps by pre-filling the questionnaire for eligible integrations.
- PC4 Using the API with raw card numbers must be specially enabled.

PCI Security Standards Council
- PC5 PCI DSS v4.0 requirements 6.4.3 (authorise and inventory scripts on payment pages) and 11.6.1 (detect changes to payment pages) became mandatory on 31 March 2025.
- PC6 In January 2025 the Council removed 6.4.3 and 11.6.1 from SAQ A and replaced them with an eligibility criterion: the merchant confirms its site is not susceptible to attacks from scripts that could affect its e-commerce systems.
