module "networking" {
  source = "../../modules/networking"

  name                 = "platform-prod"
  vpc_cidr             = "10.30.0.0/16"
  availability_zones   = var.availability_zones
  public_subnet_cidrs  = var.public_subnet_cidrs
  private_subnet_cidrs = var.private_subnet_cidrs
  tags = {
    Environment = "Prod"
    Service     = "devops-platform-api"
  }
}

module "workload_role" {
  source = "../../modules/iam"

  role_name       = "platform-prod-workload"
  trusted_service = "ec2.amazonaws.com"
  description     = "Workload role for the prod environment."
  tags = {
    Environment = "Prod"
    Service     = "devops-platform-api"
  }
}
