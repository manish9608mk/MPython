# Networking for Python and cloud deployments

IP identifies a network interface/address; a port identifies a transport endpoint. TCP provides ordered reliable bytes, not application message boundaries. UDP is datagram-oriented and does not itself guarantee delivery/order. DNS maps names to records (A/AAAA/CNAME and others); caching depends on TTL and resolver behavior. HTTPS uses TLS to authenticate the server and protect traffic in transit. Certificates must be validated; do not disable verification as a workaround.

CIDR denotes a prefix, e.g. 10.0.0.0/24. Routing uses the most specific matching prefix. Subnets partition an address space; cloud providers may reserve addresses. A bind on loopback is local, 0.0.0.0 is all IPv4 interfaces. Binding a port is different from publishing or firewall access. Container localhost refers to that container, not its host or another service.

A reverse proxy accepts requests on behalf of upstream services; it may terminate TLS, route paths and balance load. A load balancer distributes requests across targets. It is not itself a firewall or an application authorization system. Health checks and timeouts affect routing. Forwarded headers must be trusted only from approved proxies.

Troubleshooting order: name resolution -> route -> TCP connection -> TLS -> HTTP status -> application logs. Use your own services only. Useful local diagnostics: curl with timeout, lsof/ss for listening sockets, and application request IDs. [Loopback lab](02_loopback_and_cidr.py) creates a temporary TCP connection on your own machine only.
