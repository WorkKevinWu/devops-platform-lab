variable "aws_region" {
  description = "AWS region for the prod environment. Supply explicitly when planning."
  type        = string
}

variable "availability_zones" {
  description = "Availability zones for prod subnet placement. Supply zones valid for aws_region."
  type        = list(string)

  validation {
    condition     = length(var.availability_zones) > 0
    error_message = "Provide at least one availability zone."
  }
}

variable "public_subnet_cidrs" {
  description = "Optional public subnets. Empty by default to avoid public exposure."
  type        = list(string)
  default     = []
}

variable "private_subnet_cidrs" {
  description = "Optional private subnets. Empty by default."
  type        = list(string)
  default     = []
}
