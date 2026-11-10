# Week 4: Networking and IAM review

## Scope

This review covers the shared networking and IAM modules and the `dev` and `prod` Terraform roots. It records the minimum access currently declared in code. The roots do not define an application workload or its security groups, so this review does not invent workload-specific traffic or permissions.

## Review findings

| Boundary | Current definition | Minimum needed by the current configuration | Decision |
| --- | --- | --- | --- |
| Workload ingress | No workload security groups or ingress rules are created. The VPC default security group is explicitly configured with `ingress = []`. | None is defined. | Keep ingress closed. Add a narrowly sourced rule only when a specific workload and required port are defined. |
| Workload egress | No workload security groups or egress rules are created. The VPC default security group is explicitly configured with `egress = []`. | None is defined. | Keep egress closed. Add destination and port restrictions only when a specific workload requires outbound connections. |
| Subnet routing | `dev` and `prod` default both subnet CIDR lists to empty. If public subnet CIDRs are supplied, the module adds a `0.0.0.0/0` route to an Internet Gateway. It does not assign public IPv4 addresses on launch. Private subnets have no internet route and no NAT gateway is created. | No subnets or internet route are required by the default roots. | Keep public subnet inputs empty unless the environment has a documented need. The Internet Gateway route is broad network routing for explicitly requested public subnets; it is not itself a security-group ingress rule. |
| Workload role permissions | The `dev` and `prod` workload roles have no managed or inline permissions policies attached. | No AWS API permissions are required by the current roots. | Keep the roles permissionless until a workload need is identified; then grant only the required actions and resources. |
| Workload role trust | Both roots set `trusted_service = "ec2.amazonaws.com"`. The module allows that AWS service principal to call `sts:AssumeRole`. | EC2 service trust is only needed if an EC2 instance will use the role. | This is a deliberate EC2 trust boundary, not a permission grant. Confirm EC2 is the intended consumer before deploying; otherwise remove the unused role or change its principal. |
| VPC Flow Logs role trust | The networking module trusts `vpc-flow-logs.amazonaws.com` to assume its dedicated logging role. | The VPC Flow Logs service needs to assume this role to publish flow logs. | Keep the trust limited to the Flow Logs service. Account- or resource-scoped trust conditions can be considered when the deployment account and supported source ARN are known. |
| VPC Flow Logs permissions | `logs:CreateLogStream`, `logs:DescribeLogStreams`, and `logs:PutLogEvents` are scoped to the configured log group. `logs:DescribeLogGroups` uses `Resource = "*"`, with a code comment that CloudWatch Logs requires it. | The scoped log-stream actions plus the documented `DescribeLogGroups` exception. | Keep the wildcard limited to `DescribeLogGroups`; do not broaden the other logging actions. Recheck the exception if the logging design changes. |

## Changes from this review

No access rule was broadened by the current configuration review, and no narrower rule can be selected without a defined workload, network peer, or AWS account context. The current definitions already leave workload ingress and egress empty, attach no workload permissions, and default to no subnets. The only wildcard permission identified is the documented `logs:DescribeLogGroups` action required by the current Flow Logs policy design.

## Assumptions and follow-up

- These roots are validation scaffolding; no AWS resources are provisioned by this review.
- “No workload ingress or egress rules” means the Terraform modules do not create workload security groups. It does not describe rules that might be added outside these roots.
- If public subnets are later configured, document why they are needed and which resources use them before considering deployment.
- Before deploying workload roles, confirm the intended compute service and add only the permissions that workload requires.
- Consider adding `aws:SourceAccount` and an appropriate `aws:SourceArn` condition to service trust policies when the deployment account and service resource scope are established and verified.
