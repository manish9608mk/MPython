# Additional AWS services and architecture

| Service | Appropriate use | Important trade-off |
|---|---|---|
| EFS | Shared managed NFS filesystem | Network latency, throughput and storage costs |
| DynamoDB | Key-oriented managed NoSQL | Design partition/sort keys around access patterns; scans can be expensive |
| ElastiCache | Managed cache and low-latency temporary state | Eviction, invalidation and persistence choices |
| Secrets Manager | Secret storage and rotation | Access control, rotation integration and cost |
| KMS | Managed cryptographic keys | Key policy, IAM permissions, encryption context and lifecycle |
| IAM Identity Center | Workforce access and temporary credentials | Permission sets and account assignments |
| CloudTrail | API activity and audit history | Event scope, retention, delivery and costs |
| CloudWatch | Operational metrics, logs and alarms | Cardinality, retention, alarm quality and charges |

DynamoDB partition keys distribute data; sort keys enable ordered ranges within a partition. A secondary index offers another access path at extra write/storage cost. Use conditional writes for appropriate concurrency invariants. Cache-aside loads on misses and invalidates or expires after writes; consider stale data and stampedes. EFS differs from S3 object storage and EBS block devices.

## Security boundaries

IAM evaluates applicable identity/resource policies, boundaries, organization controls and explicit denies; an explicit deny overrides an allow. Use temporary workload credentials and avoid embedded access keys. ECS execution roles enable platform actions such as image pulls; task roles grant application access. Encrypt transport, restrict network access, minimize permissions and redact logs. KMS permissions are distinct from permissions to access the encrypted data. Never use real secrets in this repository.

## Reliability and cost

Availability means serving requests despite failures; durability concerns retaining data. Multi-AZ redundancy addresses some zonal failures, not all regional incidents or accidental deletion. Define RTO (acceptable recovery time) and RPO (acceptable data-loss window), then test restore procedures. Backups are not useful unless recovery is tested. Auto scaling requires capacity limits, metrics and load tests.

FinOps: tag resources, review usage/cost allocation, budget alerts and cost anomalies, eliminate idle capacity, choose suitable resource sizes and retention. Budgets are generally alerts, not universal spending caps. Evaluate data transfer, NAT, logs, snapshots and storage, not just compute. No resources are created by these notes.

References: https://docs.aws.amazon.com/wellarchitected/latest/framework/ and https://docs.aws.amazon.com/
