# R-061 · Cloud budgets, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Google Cloud Billing
- CB1 Budgets send alert emails at thresholds (defaults 50%, 90%, 100%) and can publish to Pub/Sub; they do not cap usage or spending.
- CB2 To stop spending you must act programmatically, e.g. a function triggered by the budget notification that disables billing on the project; disabling billing stops services and resources may be deleted.
- CB3 Billing data arrives with a delay (hours, up to about a day), so spend can exceed the budget before an alert fires.

AWS Budgets
- CB4 Budgets alert by email or SNS when actual or forecast cost crosses a threshold; budget actions can apply an IAM or service control policy or stop EC2 and RDS instances, automatically or after approval.
- CB5 AWS billing data updates at least once a day (Budgets refresh up to three times a day), so alerts lag.
