output "role_name" {
  description = "Name of the IAM role created by this module."
  value       = aws_iam_role.this.name
}

output "role_arn" {
  description = "Amazon Resource Name (ARN) of the IAM role created by this module."
  value       = aws_iam_role.this.arn
}
