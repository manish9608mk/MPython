variable "environment" {
  type = string
}

variable "name" {
  type = string
}

locals {
  service_config = {
    name        = var.name
    environment = var.environment
    port        = 8000
  }
}

# Built-in Terraform resource: stores values in state, no cloud provider.
resource "terraform_data" "config" {
  input = local.service_config
}

output "config" {
  value = terraform_data.config.output
}
