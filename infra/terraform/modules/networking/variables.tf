variable "name" {
  description = "Name prefix used to tag the VPC and its networking resources."
  type        = string
}

variable "vpc_cidr" {
  description = "IPv4 CIDR block assigned to the VPC."
  type        = string
}

variable "availability_zones" {
  description = "Availability zones used for subnet placement."
  type        = list(string)

  validation {
    condition     = length(var.availability_zones) > 0
    error_message = "Provide at least one availability zone."
  }
}

variable "public_subnet_cidrs" {
  description = "Optional public subnet CIDR blocks, one per availability zone. Leave empty to create no public subnets."
  type        = list(string)
  default     = []

  validation {
    condition     = length(var.public_subnet_cidrs) == 0 || length(var.public_subnet_cidrs) == length(var.availability_zones)
    error_message = "Provide either no public subnet CIDRs or exactly one per availability zone."
  }
}

variable "private_subnet_cidrs" {
  description = "Optional private subnet CIDR blocks, one per availability zone. Leave empty to create no private subnets."
  type        = list(string)
  default     = []

  validation {
    condition     = length(var.private_subnet_cidrs) == 0 || length(var.private_subnet_cidrs) == length(var.availability_zones)
    error_message = "Provide either no private subnet CIDRs or exactly one per availability zone."
  }
}

variable "tags" {
  description = "Additional tags applied to the VPC and networking resources."
  type        = map(string)
  default     = {}
}
