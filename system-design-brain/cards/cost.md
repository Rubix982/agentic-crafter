# Cloud spend: what stops the bill

Sources, fetched 2026-12-04, cited as whole documents:
- cost-gcp-budgets: Google Cloud Billing documentation, "Create, edit, or delete budgets and budget alerts".
- cost-gcp-disable: Google Cloud Billing documentation, "Disable billing usage with notifications".
- cost-gcp-spendcap: Google Cloud Billing documentation, "Manage a spend cap budget".
- cost-aws-budgets: AWS Cost Management User Guide, "Managing your costs with AWS Budgets".
- cost-aws-actions: AWS Cost Management User Guide, "Configuring budget actions".
- cost-aws-block-bedrock: AWS Cost Management User Guide, "Blocking Amazon Bedrock usage with an AI budget".

Per-user limits on model calls are in llm.unbounded-consumption and gpu.provider-limits; per-customer quotas in bl.quota-experience; who pays for shared model quota in azai.chargeback-and-quota.

### cost.budget-is-not-a-cap
- phase: operate
- ask: If a bug, a retry loop, a leaked key or an abusive user drives cloud or model spending up overnight, what stops it: an alert someone has to read, an automatic action, or a hard cap; and how late does the billing data that triggers any of them arrive?
- drives: A budget per project or account with alert thresholds; which services get a hard cap; automatic actions (deny new resources, stop instances, block model calls, disable billing) and what each would take down; separate projects or accounts so that a cap on experiments cannot stop production; the gap between spending and reporting.
- branches:
  - if you set a budget -> by default it only alerts (Google's default thresholds are 50%, 90% and 100% of actual spend); an alerts-only budget does not cap usage or spending (cost-gcp-budgets).
  - if alerts are meant to trigger action -> they arrive late: Google's actual costs typically appear within a day but sometimes take more than 24 hours, and AWS Budgets updates up to three times a day, typically 8–12 hours apart; set the budget below the money you can actually lose (cost-gcp-budgets; cost-gcp-spendcap; cost-aws-budgets).
  - if you need a hard stop on model or serverless spend -> Google's spend cap budgets pause a service for the rest of the month when estimated costs pass 100%, but only for one project and one eligible service (the Gemini API, Gemini Enterprise Agent Platform, formerly Vertex AI, Cloud Run, and Cloud Run functions), only monthly, and not instantly, with any overage billed as normal (cost-gcp-spendcap); AWS AI budgets can block new Bedrock requests at 100%, set from the organization's management account using service control policies (cost-aws-block-bedrock).
  - if you want automatic action on AWS -> budget actions can apply an IAM policy or a service control policy, or stop specific EC2 or RDS instances, either automatically or after your approval (cost-aws-actions).
  - if you consider disabling billing automatically -> it ends every service in the project, including free-tier ones; resources might be irretrievably deleted and recovery is not guaranteed; and costs incurred before the notification still arrive (cost-gcp-disable).
  - if production and experiments share one project or account -> [inferred] split them, so the cap or kill switch you are willing to use on experiments cannot take production down.
- skip when: [inferred] Never for the alert, which takes minutes to set up; automatic actions can wait until there is spending worth protecting.
- story: Google's own tutorial on disabling billing from a budget notification opens with a warning that it shuts down all resources, which might be irretrievably deleted, with no guarantee of service recovery (cost-gcp-disable).
- source: Google Cloud Billing documentation, "Create, edit, or delete budgets and budget alerts" [doc cost-gcp-budgets]
- evidence: "Setting an alerts-only budget doesn't automatically cap Google Cloud or Google Maps Platform usage or spending."
