terraform {
  required_version = ">= 1.4"
}

variable "environment" {
  description = "Synthetic deployment environment"
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "test"], var.environment)
    error_message = "Use dev or test for this local lab."
  }
}

module "service" {
  source      = "./modules/service"
  environment = var.environment
  name        = "task-api"
}

output "service_config" {
  value = module.service.config
}
