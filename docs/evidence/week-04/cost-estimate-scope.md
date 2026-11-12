# Week 4: Terraform cost estimate scope and assumptions

## Purpose

Set the inputs for a later cost-estimation run. This is a planning assumption record, not a price quote or evidence that AWS resources have been deployed. The project brief sets a maximum of **$10/month** for any separately approved AWS experiment.

## What will be estimated

Estimate the two Terraform environment roots independently:

| Root | Terraform path | Modeled configuration |
| --- | --- | --- |
| `dev` | `infra/terraform/environments/dev` | One VPC and its default security group, plus the VPC Flow Logs log group, flow log, and dedicated IAM role/policy. No subnets are created with the default empty subnet inputs. |
| `prod` | `infra/terraform/environments/prod` | Same resource types and defaults as `dev`, with the prod VPC name and CIDR. No subnets are created with the default empty subnet inputs. |

The roots contain no EC2 instances, NAT gateways, load balancers, databases, or other application workloads, so those costs are outside this estimate. If both roots are applied, their costs must be added together.

## Chosen planning assumptions

| Input | Assumption | Reason / limitation |
| --- | --- | --- |
| AWS Region | `us-west-2` (US West, Oregon) for both roots | The project does not specify a region; US West (Oregon) is the selected planning region. Supply `us-west-2` as `aws_region` when planning either root. Confirm the target account and required services can use it, and re-price before any experiment. |
| Runtime | 730 hours per month (continuous, 24/7) for a full-month comparison | Conservative monthly availability assumption. Most resources in the current root do not bill hourly, but this makes any future hourly resources comparable. No future workload runtime is implied. |
| VPC Flow Logs volume | 1 GB ingested per month, per root, as a planning baseline | There is no workload or observed log volume in this repo. This is a placeholder, not a measured forecast. Run a 10 GB/month sensitivity scenario as well before using an estimate to approve deployment. |
| Stored log volume | Assume stored bytes equal ingested bytes (1 GB-month per root at baseline; 10 GB-month per root in the sensitivity case) | This assumes no compression and is a conservative storage placeholder. Actual CloudWatch Logs storage is based on compressed data and should be replaced with observed or better-supported volume estimates when available. |
| Log retention | 30 days | Matches `retention_in_days = 30` in the networking module. |
| Pricing basis | Public on-demand/list pricing, no free-tier credit, negotiated discount, commitment, or tax assumed | A real account's discounts, credits, and taxes can change the bill. AWS Pricing Calculator estimates exclude taxes and actual use may differ. |
| Deployment scenario | Each root is costed alone; also consider the combined total if both are deployed | The normal workflow is validation-only and does not apply either root. These are hypothetical deployed-resource estimates. |

## Costs to verify before optional deployment

- VPC Flow Logs sent to CloudWatch incur vended-log ingestion and archival charges. The actual amount depends on traffic and retained data; use actual observed or conservatively modeled log volume and verify the current regional price.
- Verify whether all needed services and availability zones are available in `us-west-2` for the target AWS account.
- Recheck the combined `dev` plus `prod` amount against the project's **$10/month** limit, along with any later workload, networking, egress, support, tax, and cleanup costs.
- A one-time code estimate cannot include unmodeled traffic or prove the final bill. Check the AWS Pricing Calculator and current AWS service pricing before an approved experiment.

## References

- [Project brief and AWS experiment budget](../../project-brief.md)
- [AWS Regions and opt-in status](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html)
- [AWS VPC Flow Logs pricing notes](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
- [AWS Pricing Calculator assumptions](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/getting-started.html)
- [Infracost CLI guide](https://www.infracost.io/docs/)
