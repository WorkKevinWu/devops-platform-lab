output "vpc_id" {
  description = "ID of the prod VPC."
  value       = module.networking.vpc_id
}

output "public_subnet_ids" {
  description = "IDs of prod public subnets, if configured."
  value       = module.networking.public_subnet_ids
}

output "private_subnet_ids" {
  description = "IDs of prod private subnets, if configured."
  value       = module.networking.private_subnet_ids
}

output "workload_role_arn" {
  description = "ARN of the prod workload role."
  value       = module.workload_role.role_arn
}
