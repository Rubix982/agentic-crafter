# R-125 · Money amounts, from memory

Written 2026-12-04 by Claude from memory, before fetching the sources.

Stripe documentation (currencies)
- MN1 API amounts are integers in the currency's smallest unit: 1000 means $10.00 (cents) for USD.
- MN2 Zero-decimal currencies (e.g. JPY, KRW, VND, CLP) have no minor unit: an amount of 500 means ¥500, not ¥5.
- MN3 Some currencies have three decimal places (BHD, JOD, KWD, OMR, TND), and Stripe requires the last digit to be 0 for them (amounts must be divisible by 10).
- MN4 Stripe has a minimum charge amount (about $0.50 USD equivalent) and maximum amounts that depend on currency.

PostgreSQL documentation
- MN5 Floating-point types (real, double precision) are inexact; for monetary amounts where exactness is required, use numeric (decimal) — the docs recommend numeric for money.
- MN6 The money type stores a fixed fractional precision determined by the database's lc_monetary locale setting, so moving data between databases with different locales can misread amounts; it does not store the currency.

Python documentation (decimal)
- MN7 Binary floats cannot represent 0.1 exactly: 0.1 + 0.1 + 0.1 - 0.3 is not 0 with floats but is exactly 0 with Decimal; decimal is suitable for accounting/financial applications.
- MN8 Decimal supports configurable rounding modes (e.g. ROUND_HALF_EVEN, banker's rounding, the default; ROUND_HALF_UP) and quantize() to fix the number of decimal places.
