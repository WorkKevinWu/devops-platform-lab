output "vpc_id" {
  description = "ID of the VPC created by this module."
  value       = aws_vpc.this.id
}

output "public_subnet_ids" {
  description = "IDs of the public subnets, ordered to match public_subnet_cidrs."
  value       = [for key in sort(keys(aws_subnet.public)) : aws_subnet.public[key].id]
}

output "private_subnet_ids" {
  description = "IDs of the private subnets, ordered to match private_subnet_cidrs."
  value       = [for key in sort(keys(aws_subnet.private)) : aws_subnet.private[key].id]
}
