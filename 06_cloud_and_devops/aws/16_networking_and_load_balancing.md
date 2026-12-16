# AWS networking and load balancing — extensions

The original VPC, EC2 and ECS notes cover basic subnets, routing and services. This reference fills the next topics without provisioning resources.

## Routing and network boundaries

A public subnet has a route to an Internet Gateway; an instance also needs appropriate addressing and permissions to communicate publicly. A private subnet lacks a direct Internet Gateway route. A public NAT gateway can provide outbound IPv4 connectivity for private workloads via an Internet Gateway; it does not expose those workloads for unsolicited incoming internet connections. NAT gateways can incur hourly and data-processing charges. Availability and routing choices depend on deployment design.

Security groups are stateful resource-level controls. Network ACLs are stateless subnet-level controls with ordered allow/deny rules; return traffic must be considered explicitly. Neither replaces IAM or application authentication.

Gateway endpoints for S3 and DynamoDB route supported traffic without an Internet Gateway or NAT device. Interface endpoints use private IPs through PrivateLink and generally have associated charges. Endpoint policies, IAM and service policies still apply. DNS resolution and route tables are distinct concerns.

## Load balancing and DNS

Route 53 hosts DNS zones and records, with routing policies and health-related options. DNS routing is not a substitute for a reverse proxy. An ALB routes HTTP/HTTPS requests using listener rules, paths and hosts; an NLB is intended for transport-level workloads. Target groups register destinations and health checks. Terminate TLS using appropriate certificates, allow only intended traffic and protect the application at every layer.

## Reference layout

Internet -> public ALB across availability zones -> private ECS tasks -> private RDS. Security-group references restrict traffic between tiers. Workload roles grant access to S3 and other APIs. Private endpoints or carefully scoped egress provide needed service access. Route 53 maps the hostname; CloudWatch collects operational signals.

This is an architecture example, not deployed infrastructure. NAT, ALB, endpoints, ECS and RDS can all incur charges.

References: https://docs.aws.amazon.com/vpc/latest/userguide/ and https://docs.aws.amazon.com/elasticloadbalancing/
