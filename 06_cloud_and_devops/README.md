# Phase 06 — Cloud and DevOps

[Back to repository](../README.md) · [Docker learning map](../00_overview/12_docker_containerization.ipynb) · [AWS learning map](../00_overview/13_aws_cloud.ipynb)

A gap-first reference library. Original Docker exercises and AWS service notes remain available. These additions connect Python applications to infrastructure, local deployment and operations. Repository content is separate from personal mastery and actual cloud deployment.

| Area | Reference |
| --- | --- |
| Linux and shell | [Permissions, processes, shell](linux/01_shell_processes_and_permissions.md), [temporary shell lab](linux/02_shell_lab.sh) |
| Networking | [DNS, TCP, CIDR, proxies](networking/01_networking_reference.md), [loopback lab](networking/02_loopback_and_cidr.py) |
| Docker | [Original theory and practice](docker/), [multi-stage, non-root, Compose Task API stack](docker/practice/10_task_api_stack/) |
| AWS | [Original service notes](aws/), [networking and load balancing](aws/16_networking_and_load_balancing.md), [additional storage, security and resilience](aws/17_storage_security_and_resilience.md) |
| AWS SDK | [Offline S3 SDK stub](aws/18_sdk_stub/) |
| Terraform | [Local variables, module, state and plan lab](terraform/local_reference/) |
| Kubernetes | [Stateless manifest, probes, service and security](kubernetes/local_reference/) |
| Observability | [Signals, SLOs and release operations](observability/README.md), [synthetic metrics example](observability/01_metrics_and_alerts.py) |
| CI/CD | [Inactive container build template](ci/) |

## Manual execution

Study and run each Docker, AWS, Terraform and Kubernetes
example individually using its project instructions.

Install Python SDK dependencies inside a dedicated virtual environment.
Use local or simulated examples before working with live cloud services.

Review resource costs and cleanup instructions before deployment.

Local Docker builds, port mapping, volume persistence,
networking, Compose and the FastAPI/PostgreSQL stack
have passed practical verification. The AWS SDK Stubber
lab passed without contacting AWS.

Terraform and Kubernetes deployment remain unverified.

## Boundaries

Kubernetes manifest inspection is not server-side validation or deployment. The CI sample is inactive. AWS architecture, Terraform cloud provider integration, ECR/ECS deployment, real monitoring infrastructure, image vulnerability scans and FinOps cloud billing remain study/manual practice topics. The old examples have not been exhaustively audited line by line. No paid services or cloud resources were created by this expansion.
