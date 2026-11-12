module "networking" {
  source = "../../modules/networking"

  name                 = "platform-dev"
  vpc_cidr             = "10.20.0.0/16"
  availability_zones   = var.availability_zones
  public_subnet_cidrs  = var.public_subnet_cidrs
  private_subnet_cidrs = var.private_subnet_cidrs
  tags = {
    Environment = "Dev"
    Service     = "devops-platform-api"
  }
}

module "workload_role" {
  source = "../../modules/iam"

  role_name       = "platform-dev-workload"
  trusted_service = "ec2.amazonaws.com"
  description     = "Workload role for the dev environment."
  tags = {
    Environment = "Dev"
    Service     = "devops-platform-api"
  }
}
