# R-186 · Model providers' use of API data, from memory (training data to about mid-2026)

Written 2026-12-05 by Claude from memory, before reading any source.

PD1 Google Gemini API: when you use Unpaid Services (free tier, Google AI Studio), Google uses submitted content and responses to provide, improve and develop its products, and human reviewers may read them; don't submit sensitive or personal information to Unpaid Services. Paid Services: Google doesn't use prompts or responses to improve products; logged for a limited period for abuse monitoring and legal requirements.
PD2 Gemini API Unpaid Services aren't available / may not be used for apps serving users in the EEA, Switzerland or the UK? (something like: if you are in the EEA/UK/CH, you must use Paid Services when making API clients available to users there).
PD3 OpenAI API: data sent to the API is not used to train models by default (since March 2023) unless you opt in; abuse-monitoring logs retained up to 30 days; zero data retention available for eligible endpoints/customers on approval.
PD4 Anthropic API (commercial): Anthropic doesn't train on API inputs/outputs by default; retains API data for a limited period (30 days, changed to 7 days in 2025?) for trust and safety; zero data retention agreements available; consumer Claude apps changed in 2025 to let users opt in to training with longer retention.
PD5 All three offer data processing addenda for GDPR; enterprise tiers add controls.
