# Week 4: Proposed policy baseline

**Status:** Proposed for team agreement. These rules describe the current Terraform scaffolding and should be treated as the baseline for the Week 4 policy checks once accepted.

## Policy tool choice

**Recommendation: use Checkov** for both the existing Terraform security scan and the custom Week 4 rules. The repository already installs and runs Checkov against both Terraform roots locally and in CI (`make terraform-security`), so this choice adds no second scanner or new CI setup. Checkov scans Terraform and supports custom Python or YAML policies, which lets us enforce project-specific rules in addition to its built-in checks ([Checkov custom policies](https://www.checkov.io/3.Custom%20Policies/Custom%20Policies%20Overview.html)).

The existing scan command is:

```sh
make terraform-security
```

That command currently runs Checkov's built-in Terraform checks. The agreed baseline still needs to be translated into custom rules and then added to this command and CI. Checkov scans configuration; it does not inspect live AWS resources. No policy rule or scan result is claimed by this tool-selection decision.

## Scope

Apply these checks to Terraform in `infra/terraform/environments/dev` and `infra/terraform/environments/prod`, including resources from the shared modules. This is a static configuration baseline; it does not inspect live AWS resources. The current roots are validation scaffolding and define no application workload or workload security groups.

## Rules to agree

| Area | Fail when | Allowed exception / rationale |
| --- | --- | --- |
| Unrestricted ingress | A security-group ingress rule allows `0.0.0.0/0` or `::/0` to any port. This includes SSH (22), RDP (3389), and databases such as PostgreSQL (5432) or MySQL (3306). | A future public web endpoint may expose TCP 80 and/or 443 to the internet only when its owner, purpose, and resource are documented and reviewed. Keep administrative and database ports restricted to an approved private/VPN/CIDR source. No workload ingress is needed today. |
| Public access and routing | Public subnet CIDR inputs are non-empty without an approved experiment record; a resource enables public access; or a resource receives a public IP / internet route without an explicit exposure decision. | Public subnets or public endpoints require a written reason, named resources, and an experiment plan. Public subnet routing alone is not equivalent to an internet-reachable workload, but it enables exposure and therefore needs review. Defaults remain empty. |
| Encryption | A supported data store, disk, or log destination lacks encryption at rest, or a transport endpoint does not require TLS where the service supports it. | CloudWatch Logs service-managed encryption at rest is accepted for this project. A customer-managed KMS key is not required unless a later policy says so. Do not treat this exception as permission to disable encryption. |
| Required logging | VPC Flow Logs are absent, do not capture `ALL` traffic, lack a destination, or have no retention period. | Set retention to 30 days for this learning project. Longer retention may be required by a future compliance or incident-response requirement. Flow Logs are network metadata, not application logs. |
| Broad IAM permissions | A workload role grants `Action = "*"`, `Resource = "*"`, or an equivalent broad wildcard permission. Also fail permissions that are not tied to an identified workload need. | Allow only the documented `logs:DescribeLogGroups` permission with `Resource = "*"` in the dedicated VPC Flow Logs role; the current review records this as a service requirement. Scope all other Flow Logs actions to the configured log group. Workload roles currently need no permissions. |
| Role trust | A role trusts an unexpected principal or an overly broad principal such as `*`. | EC2 trust on a workload role is acceptable only while EC2 is the intended consumer. The Flow Logs role may trust `vpc-flow-logs.amazonaws.com`. Add account/resource trust conditions once the deployment account and resource scope are known and verified. |

## Review and exception process

An exception should identify the resource, rule, reason, owner, and when it should be reviewed again. Do not suppress an entire policy category to allow one resource. Revisit this baseline when a workload is added, the deployment target changes, or retention/compliance requirements are defined.

## Decisions still needed

- Confirm whether the TCP 80/443 public web exception is acceptable for future workloads, with per-resource documentation and review.
- Confirm that 30-day Flow Logs retention and AWS-managed CloudWatch Logs encryption meet the portfolio's current requirements.
- Confirm EC2 remains the intended workload-role consumer; otherwise remove the role or update its trust principal.

