# Networking module

Creates a VPC and optional public and private subnets across the supplied availability zones.

## Inputs

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | `string` | yes | Name prefix for the VPC and related resources. |
| `vpc_cidr` | `string` | yes | IPv4 CIDR block for the VPC. |
| `availability_zones` | `list(string)` | yes | Availability zones for subnet placement; at least one is required. |
| `public_subnet_cidrs` | `list(string)` | no | Public subnet CIDRs. When non-empty, provide one per availability zone. |
| `private_subnet_cidrs` | `list(string)` | no | Private subnet CIDRs. When non-empty, provide one per availability zone. |
| `tags` | `map(string)` | no | Extra tags applied to created resources. |

## Outputs

| Name | Description |
| --- | --- |
| `vpc_id` | ID of the VPC. |
| `public_subnet_ids` | Public subnet IDs, ordered to match `public_subnet_cidrs`. |
| `private_subnet_ids` | Private subnet IDs, ordered to match `private_subnet_cidrs`. |

## Network behavior

Public subnets receive a route to an internet gateway, but do not automatically map public IPv4 addresses on launch. Private subnets have a dedicated route table with no internet egress route; this module does not create NAT gateways. Review any intended public exposure and traffic costs before a separately approved apply.

## Example

```hcl
module "networking" {
  source = "../../modules/networking"

  name                   = "example-dev"
  vpc_cidr               = "10.20.0.0/16"
  availability_zones     = ["us-east-1a", "us-east-1b"]
  public_subnet_cidrs    = ["10.20.1.0/24", "10.20.2.0/24"]
  private_subnet_cidrs   = ["10.20.11.0/24", "10.20.12.0/24"]
}
```
