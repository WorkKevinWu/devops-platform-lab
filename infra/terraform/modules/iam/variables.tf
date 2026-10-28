variable "role_name" {
  description = "Name of the IAM role to create."
  type        = string

  validation {
    condition     = length(var.role_name) > 0 && length(var.role_name) <= 64
    error_message = "The role name must contain between 1 and 64 characters."
  }
}

variable "trusted_service" {
  description = "AWS service principal allowed to assume this role, such as ec2.amazonaws.com."
  type        = string

  validation {
    condition     = length(trimspace(var.trusted_service)) > 0
    error_message = "Provide a non-empty AWS service principal."
  }
}

variable "description" {
  description = "Human-readable purpose of this IAM role."
  type        = string
  default     = "Managed by Terraform."
}

variable "tags" {
  description = "Additional tags applied to the IAM role."
  type        = map(string)
  default     = {}
}
