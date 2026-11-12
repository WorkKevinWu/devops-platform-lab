# Week 4: Infracost scan results

## Run

The scan was run from the repository root in Ubuntu after adding the root-level `infracost.yml` project configuration:

```sh
infracost scan
```

The latest recorded summary was supplied by the user on 2026-11-12 from Ubuntu. It shows the scan completed for both configured projects.

The user also supplied the per-resource inspection output using:

```sh
infracost inspect --project dev --group-by resource
infracost inspect --project prod --group-by resource
infracost inspect --project dev --costs-only
infracost inspect --project prod --costs-only
```

## Reported summary

| Project | Resources | Monthly cost | FinOps count | Tagging count |
| --- | ---: | ---: | ---: | ---: |
| `dev` | 7 | $0 | 2 | 1 |
| `prod` | 7 | $0 | 2 | 1 |
| **Total** | **14 (6 costed, 8 free)** | **$0** | **4** | **2** |

Guardrails: 0. Budgets: 0. The latest screenshot shows no warning markers beside the FinOps or Tagging counts. The earlier scan did show tagging warning markers; the newer summary appears after the tag updates. The counts are recorded as displayed and are separate from the monthly cost total.

## Per-resource estimate

The supplied `--group-by resource` output showed seven resource instances in each project, all at **$0/month**. The `--costs-only` output identified these three resource types per project as costed, each with a reported monthly cost of **$0**:

| Resource type | Count per project | Reported monthly cost per project |
| --- | ---: | ---: |
| `aws_vpc` | 1 | $0 |
| `aws_flow_log` | 1 | $0 |
| `aws_cloudwatch_log_group` | 1 | $0 |

The other four resource instances per project (`aws_iam_role` twice, `aws_iam_role_policy` once, and `aws_default_security_group` once) appeared in the resource listing at $0 and were counted as free in the summary.

## Interpretation and limitations

- `$0/month` is the estimate reported for the modeled Terraform resources; it is not a guarantee that deployment would incur no charges.
- The supplied resource-level output reports `aws_flow_log` and `aws_cloudwatch_log_group` at $0, and no usage volume is shown. The explicit planning assumption of 1 GB of Flow Logs ingested per month per environment was not supplied in `infracost.yml` or an Infracost usage file. The Infracost total therefore excludes this usage-dependent cost.
- The AWS Pricing Calculator flow used for this estimate did not expose a clearly labeled VPC Flow Logs / vended-log input. To close that gap, the vended-log and log-storage unit rates were checked against AWS's public Price List for CloudWatch in `us-west-2` and calculated manually below. This is an estimate from public list rates, not a saved AWS Pricing Calculator quote.
- The estimate assumes the scope and inputs recorded in [`cost-estimate-scope.md`](cost-estimate-scope.md): `us-west-2`, 730 hours/month, no subnets or compute workloads, and 30-day log retention. The 1 GB/month Flow Logs input is a placeholder, not measured usage.
- Before any optional deployment, review the detailed resource breakdown for each project, verify Flow Logs costs and current regional prices, and compare the combined dev/prod estimate with the project's $10/month experiment limit.
- This is a static cost estimate. No AWS resources were provisioned.

## Step 5: pre-deployment price verification

**Status: usage-based charges have been priced for the recorded scenarios; a service-specific AWS Pricing Calculator quote is not available for this VPC Flow Logs configuration.** The public AWS Price List was checked for the selected `us-west-2` region on 2026-11-12, and the Flow Logs ingestion and CloudWatch Logs storage rates and arithmetic are recorded below. The AWS Pricing Calculator was opened and checked for a clearly labeled VPC Flow Logs / vended-log input, but that input was not available in the flow used here. The figures below are therefore a transparent regional price-list calculation, not a calculator-generated or saved quote.

The configured Terraform roots have no deployed workload and no measured log traffic. The 1 GB and 10 GB monthly volumes are planning scenarios only. Before any optional deployment, replace these placeholders with a measured log-volume estimate for the intended workload, recheck the regional rates, and recalculate storage using the expected retained volume. AWS notes that calculator estimates depend on the region and service details, exclude taxes, and do not include Free Tier unless specifically stated. No Free Tier credit or account discount is applied in this record.

For the currently modeled scope, the usage-based regional estimate is **$0.53/month per environment at 1 GB/month** and **$5.30/month per environment at 10 GB/month**, assuming stored GB-month equals ingested GB. If both roots run, these become **$1.06/month** and **$10.60/month**, respectively, for the modeled Flow Logs charges. The 10 GB combined case is above the project's $10/month experiment limit before any other charges; it needs a lower-volume assumption or explicit budget adjustment before optional deployment.

## Usage-based Flow Logs estimate

The AWS Price List file `https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/us-west-2/index.json` returned the following current `us-west-2` public on-demand rates when checked on 2026-11-12:

| Charge | AWS Price List usage type | Unit rate |
| --- | --- | ---: |
| Vended Logs delivered to CloudWatch Logs, first tier | `USW2-VendedLog-Bytes` | $0.50 per GB ingested (first 10 TiB) |
| CloudWatch Logs Standard storage | `USW2-TimedStorage-ByteHrs` | $0.03 per GB-month |

Use the same usage assumptions for each root: 30-day retention, no free-tier allowance, discounts, or taxes, and stored GB equal to ingested GB (no compression assumed).

| Scenario | Ingested per root | Stored per root | `dev` estimate | `prod` estimate | Combined if both run |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1 GB/month | 1 GB-month | $0.53/month | $0.53/month | $1.06/month |
| Sensitivity | 10 GB/month | 10 GB-month | $5.30/month | $5.30/month | $10.60/month |

Calculation per root: `ingested GB × $0.50 + stored GB-month × $0.03`. The baseline combined estimate stays below the project's $10/month experiment limit for these log charges alone. The 10 GB/root combined sensitivity is $0.60/month over that limit before any other resource, workload, tax, or data-transfer charges; do not use that combined scenario for an experiment without reducing usage or changing the budget. If only one root is deployed, its sensitivity estimate is $5.30/month for the modeled log charges.

These prices and volumes are assumptions, not a forecast from measured traffic. Verify the latest rate, actual log volume, compressed stored size, and free-tier eligibility in the target account before optional deployment. The static Infracost total remains $0 because it was not supplied the log volume; do not add this manually priced component twice if a future Infracost usage model includes it. Use `infracost inspect --failing` if you need to confirm whether any FinOps or tagging policy failures remain.

## References

- [AWS VPC Flow Logs pricing guidance](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
- [AWS CloudWatch pricing and vended logs example](https://aws.amazon.com/cloudwatch/pricing/)
- [AWS CloudWatch public Price List for `us-west-2`](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudWatch/current/us-west-2/index.json)
- [AWS Pricing Calculator guide](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/getting-started.html)
- [AWS Pricing Calculator estimate assumptions, including Free Tier handling](https://docs.aws.amazon.com/pdfs/pricing-calculator/latest/userguide/aws-pc.pdf)
