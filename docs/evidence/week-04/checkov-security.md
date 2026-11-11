# Week 4: Checkov security scan

## Command and scope

The local validation target runs Checkov against each Terraform root:

```sh
make terraform-security
```

Equivalent per-root commands from the Makefile are:

```sh
checkov -d infra/terraform/environments/dev --framework terraform
checkov -d infra/terraform/environments/prod --framework terraform
```

Checkov is also installed and run in `.github/workflows/terraform.yml` as part of the Terraform CI validation job. The CI workflow does not run `terraform apply`.

## Results supplied on 2026-11-11

The pasted Checkov 3.3.30 output reported the following for each of the `dev` and `prod` scans. Each scan completed the Terraform framework scan across 12 files.

| Root | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: |
| `dev` | 31 | 0 | 2 |
| `prod` | 31 | 0 | 2 |

No failed checks were reported. The two skips are intentional and documented on the CloudWatch log group in `infra/terraform/modules/networking/main.tf`:

- `CKV_AWS_158`: no customer-managed KMS key is configured. CloudWatch Logs still encrypts data at rest with service-managed encryption by default; a customer-managed key is deferred for this learning project.
- `CKV_AWS_338`: retention is set to 30 days rather than Checkov's one-year recommendation. This is a storage-cost choice for the portfolio, not a compliance retention claim.

The output's notice that Checkov 3.4.3 is available is informational. The recorded scan used version 3.3.30; the notice did not cause a failed check.

## Interpretation and limits

The scan found no actionable failures in the Terraform definitions it checked. A skipped check is an explicit exception, not a passing check. The scan is static analysis: it does not inspect live AWS resources or prove that any future deployment is safe. No AWS resources were provisioned as part of this scan.
