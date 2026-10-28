# IAM role module

Creates one IAM role that a specified AWS service can assume. The role has no permissions attached by this module.

## Inputs

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `role_name` | `string` | yes | Role name, from 1 to 64 characters. |
| `trusted_service` | `string` | yes | AWS service principal allowed to assume the role, such as `ec2.amazonaws.com`. |
| `description` | `string` | no | Human-readable role purpose. Defaults to `Managed by Terraform.` |
| `tags` | `map(string)` | no | Additional role tags. `ManagedBy = Terraform` is always set by the module. |

## Outputs

| Name | Description |
| --- | --- |
| `role_name` | Name of the role. |
| `role_arn` | ARN of the role. |

## Trust and permissions

The trust policy allows only the supplied AWS service principal to call `sts:AssumeRole`. This controls who can use the role; it does not grant access to AWS APIs. No managed or inline permissions policies are attached. Add only the permissions required by a specific workload in a later, reviewable change.

## Example

```hcl
module "workload_role" {
  source = "../../modules/iam"

  role_name       = "example-dev-workload"
  trusted_service = "ec2.amazonaws.com"
  description     = "Role assumed by the example development workload."

  tags = {
    Environment = "dev"
  }
}
```
