# Terraform local-only lab

Infrastructure as code declares desired resources; providers translate configuration to API operations. Resources manage objects; data sources read information. Variables accept inputs, locals compute values, outputs expose selected results, modules encapsulate reusable configuration. Terraform builds a dependency graph and compares configuration with state to plan changes.

This lab uses only terraform_data (built-in provider) with a local module. No AWS provider or credentials, no remote API, no cloud infrastructure. Requires Terraform 1.4+. Work in a scratch copy so generated plans and state are not in the learning repository.

    terraform init -backend=false -input=false
    terraform fmt -check -recursive
    terraform validate
    terraform plan -input=false

Plan is a preview, not a guarantee of a later apply. The example needs no apply. A real cloud plan may query APIs and an apply can incur charges. Review every planned change. State maps configuration addresses to actual objects, can include secrets, and must be protected. Remote state uses a configured backend; team use requires access controls, encryption, versioning and locking where supported. Sensitive output flags do not encrypt state. Never commit state or saved plans. Provider versions and lockfiles support reproducibility; commit reviewed provider lockfiles for real projects.

Official reference: https://developer.hashicorp.com/terraform/language/resources/terraform-data
