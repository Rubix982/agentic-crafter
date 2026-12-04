# R-084 · SMS pumping, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Twilio documentation on SMS pumping / toll fraud
- SP1 SMS pumping (also called artificially inflated traffic) is when fraudsters use a form that sends SMS, such as a one-time-code request, to send large numbers of messages to number ranges they control, often in specific countries, sharing the revenue with complicit carriers; the business pays for every message.
- SP2 Signs: a sudden rise in messages to countries or number ranges you do not normally serve, often sequential numbers, and a low verification conversion rate (codes requested but not entered).
- SP3 Controls: allow sending only to countries you serve (geo permissions), rate-limit by phone number, IP and session, add bot detection before sending, slow down repeated requests, monitor conversion rates, and use the provider's automatic fraud blocking (Twilio Verify Fraud Guard).
