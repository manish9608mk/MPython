# Kubernetes reference

Pod: smallest deployable workload unit. Deployment: reconciles replicas through ReplicaSets and supports rolling updates. Service: stable network identity for selected Pods; ClusterIP is internal. Ingress/Gateway: route external traffic when a suitable controller exists. Namespace: logical scope, not by itself a security boundary.

Readiness controls whether a Pod receives Service traffic; liveness can trigger a container restart; startup probes allow slow initialization. Requests affect scheduling; limits constrain resources. ConfigMaps hold nonsecret configuration, Secrets require deliberate access control and encryption at rest (base64 is not encryption). StatefulSets and persistent volume claims address particular stateful workloads; use a tested database strategy rather than assuming a Deployment makes a database durable.

The [manifest](deployment.yml) is a small stateless HTTP demo, not the FastAPI application and not a production file server. It uses a non-root container, internal Service, resource requests/limits and probes. It has no cloud load balancer. No kubectl command is executed automatically.

If you already have a disposable local Kubernetes cluster, confirm its current context before any change. Apply only within a new dedicated namespace on that local cluster. Inspect Pods, Deployment rollout and Service; a local port-forward can demonstrate traffic. Remove only the exact demo resources you created. Do not use a shared/production cluster. Manifest inspection does not establish Kubernetes schema validity or cluster behavior. Local deployment remains unverified.

Official reference: https://kubernetes.io/docs/concepts/
