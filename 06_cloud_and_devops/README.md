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

## Default verification

From this phase folder (Python 3.10+, Bash):

    python3 verify_new_lessons.py

The five checks cover syntax, file/build-context layout, shell, loopback TCP/CIDR and synthetic metrics. No Docker daemon, Terraform, Kubernetes cluster, real credentials or cloud access are required.

## Optional local tool checks

If Docker Compose and Terraform are already installed:

    python3 verify_new_lessons.py --docker-config --terraform

Compose config validates the model using synthetic values; it never builds or starts containers. Terraform runs init (no backend), format check, validate and plan in a temporary copy with only the built-in provider; it never applies. Neither check proves a running deployment.

The optional AWS SDK stub uses a dedicated environment:

    python3 -m venv /tmp/mpython-phase06-sdk
    /tmp/mpython-phase06-sdk/bin/python -m pip install "boto3>=1.35,<2"
    /tmp/mpython-phase06-sdk/bin/python verify_new_lessons.py --sdk

No live AWS calls. Run the Compose stack manually only if you have a suitable local Docker environment and understand resource usage, credentials and cleanup. Follow its README. Do not deploy or provision cloud resources as part of the default verification.

## Boundaries

Kubernetes manifest inspection is not server-side validation or deployment. The CI sample is inactive. AWS architecture, Terraform cloud provider integration, ECR/ECS deployment, real monitoring infrastructure, image vulnerability scans and FinOps cloud billing remain study/manual practice topics. The old examples have not been exhaustively audited line by line. No paid services or cloud resources were created by this expansion.
