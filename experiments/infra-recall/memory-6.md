# R-115 · Network exposure, from memory

Written 2026-12-04 by Claude from memory, before fetching the sources.

NSA/CISA joint advisory AA23-278A, "NSA and CISA Red and Blue Teams Share Top Ten Cybersecurity Misconfigurations" (October 2023)
- NC1 The ten misconfigurations: default configurations of software and applications; improper separation of user/administrator privilege; insufficient internal network monitoring; lack of network segmentation; poor patch management; bypass of system access controls; weak or misconfigured MFA methods; insufficient ACLs on network shares and services; poor credential hygiene; unrestricted code execution.
- NC2 Lack of network segmentation lets an attacker who gets a foothold move laterally across the network (e.g., from IT to OT systems); recommended fix is segmenting with firewalls/DMZs and restricting traffic between segments.
- NC3 The advisory puts much of the burden on software makers: "secure by design" and "secure by default" principles, e.g. no default passwords, MFA by default.

AWS documentation
- NA1 Put databases and internal services in private subnets with no route to an internet gateway; only load balancers / public endpoints in public subnets; outbound internet for private subnets via a NAT gateway.
- NA2 Security groups are stateful, allow-only rules attached to instances/ENIs; network ACLs are stateless and apply to subnets; use security groups referencing other security groups (e.g., DB allows only the app tier's security group) instead of CIDR ranges.
- NA3 Do not open SSH/RDP (22/3389) to 0.0.0.0/0; use Session Manager or a bastion instead.
- NA4 RDS has a "Publicly accessible" setting; when No, the DB instance has no public IP address; it should be No for production databases; even when Yes, security groups still control access.
- NA5 Use VPC Flow Logs to monitor traffic; VPC endpoints (PrivateLink) to reach AWS services without the internet.
