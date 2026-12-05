# R-190 · Stripe Connect platform liability, from memory

Written 2026-12-05 by Claude from memory, before reading any source.

C1 Connect has had three account types, Standard, Express and Custom; newer docs describe the same choices as "controller properties": who pays Stripe's fees, who is responsible for losses (negative balances), who collects verification requirements, and which dashboard the account gets.
C2 With Standard accounts the connected account carries refunds, disputes and negative balances; with Express and Custom the platform is ultimately liable for negative balances.
C3 Charge types: direct charges (created on the connected account; it pays Stripe's fees and handles disputes; the platform takes an application fee), destination charges (created on the platform and transferred; the platform pays fees and is liable for refunds and disputes), separate charges and transfers (platform charges, then transfers to one or more accounts).
C4 Refunding a direct charge does not refund the application fee unless refund_application_fee is set; then it is refunded in proportion.
C5 With destination charges, a refund can pull the money back from the connected account with reverse_transfer; a dispute debits the platform's balance and the platform may reverse the transfer itself.
C6 For Custom accounts the platform collects verification information itself; Standard and Express use Stripe's hosted onboarding.
C7 If a connected account's balance goes negative and the platform is liable, Stripe debits the platform's balance.
