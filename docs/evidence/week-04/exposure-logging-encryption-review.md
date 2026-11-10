# Week 4: Public exposure, logging, encryption, and privilege review

## Scope and assumptions

Reviewed all Terraform files under `infra/terraform`, the `dev` and `prod` roots, and the local-state decision in ADR 0002. This is a code review only: no AWS account was queried and no resources were deployed. Findings describe what these definitions would configure when applied.

Assumptions:

- The `dev` and `prod` roots are validation scaffolding; neither currently declares application instances or workload security groups.
- Public subnet inputs are intentionally optional for future experiments, but their defaults should remain empty unless public routing is needed.
- Thirty days is the intended flow-log retention for this learning project; no longer compliance or incident-response retention requirement has been specified.
- AWS-managed CloudWatch Logs encryption is acceptable for this project unless a customer-managed KMS key is later required by policy.

## Findings and decisions

| Area | Finding | Decision / exception |
| --- | --- | --- |
| Public exposure | Both roots default public and private subnet CIDR lists to `[]`, so the default configuration creates no subnets. If public CIDRs are supplied, the module creates an Internet Gateway route for `0.0.0.0/0`. Public subnets set `map_public_ip_on_launch = false`; no workload is attached to them by these roots. No IPv6 ranges or routes are declared. | Default is closed to public subnet creation. Keep public inputs empty absent a documented need. The public route is an intentional capability of the reusable module, not enabled by default; any later workload with an assigned public/EIP address would need a separate exposure review. AWS documents that internet reachability also depends on addressing and routing. |
| Network controls | The module empties ingress and egress on the VPC default security group and creates no workload security groups. Private route tables have no internet route or NAT gateway. | No broad security-group rule found. Workload-specific network controls remain undefined because no workload is declared. |
| Logging | VPC Flow Logs are configured for `traffic_type = "ALL"` and sent to `/aws/vpc-flow-logs/${var.name}` in CloudWatch Logs. The group explicitly retains data for 30 days. Flow Logs capture IP traffic metadata; they are not application logs or packet payload capture. | Logging is enabled for accepted and rejected traffic metadata. Thirty-day retention is a project choice, not a compliance claim; revisit if investigation or retention requirements change. Retention also limits ongoing storage compared with CloudWatch's default of indefinite retention. |
| Encryption | No `kms_key_id` is set on the log group, and no KMS key is defined. CloudWatch Logs encrypts log data at rest with service-managed encryption by default. | The Checkov `CKV_AWS_158` skip is justified for this portfolio because encryption remains enabled by AWS and customer-managed key administration/cost is deferred. If policy requires customer-managed keys, remove the skip and add a KMS key plus its key policy. |
| Retention exception | The Checkov `CKV_AWS_338` skip records a 30-day retention choice instead of a one-year baseline. | The exception is justified only by the stated learning-project storage-cost constraint. It is not suitable evidence of compliance with a longer retention requirement. |
| IAM privilege | Dev/prod workload roles trust EC2 and have no attached permissions policies. The Flow Logs role is separate; stream actions are scoped to the configured log group, while `logs:DescribeLogGroups` uses `Resource = "*"`. | Workload roles currently grant no AWS API permissions. Keep that state until a concrete need exists. Keep the wildcard confined to `DescribeLogGroups`; AWS's Flow Logs publishing policy documentation uses wildcard resource scope for the required logging permissions. |
| Service trust | The Flow Logs role trusts `vpc-flow-logs.amazonaws.com`, with no `aws:SourceAccount` or `aws:SourceArn` conditions. The generic IAM module likewise accepts an AWS service principal; the roots supply EC2. | The service principal is limited to the intended AWS services, but the Flow Logs trust could be narrowed against confused-deputy use. Add account/flow-log ARN conditions when a deployment account is selected; AWS recommends both conditions. The EC2 workload trust is acceptable only if EC2 remains the intended role consumer. |
| Terraform state | ADR 0002 keeps state local; `.gitignore` excludes `*.tfstate` and `*.tfstate.*`. No remote state or encryption resource is configured here. | Local state remains the intended default. Keep state files out of version control and protect the developer machine/backups; local filesystem encryption is outside these Terraform definitions. |

## Changes and follow-up

No Terraform behavior was changed during this review. The public subnet route is conditional on explicit non-empty inputs, the security group is empty, and workload permissions are absent. The two Checkov skips are documented exceptions with scope and rationale. The main hardening follow-up is to add account and flow-log ARN conditions to the Flow Logs role trust once the target account and deployment scope are known. A later policy-check step can enforce empty public subnet defaults and detect unrestricted ingress or broad IAM policies.

## References

- [AWS: Enable internet access for a VPC using an internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html)
- [AWS: Encrypt log data in CloudWatch Logs using AWS KMS](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/encrypt-log-data-kms.html)
- [AWS: Working with log groups and log streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html)
- [AWS: IAM role for publishing flow logs to CloudWatch Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-iam-role.html)
- [AWS: Logging IP traffic using VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
