**Should our AI query the Kubernetes API directly every time a user asks "Show me cluster health," or should we first collect and store Kubernetes state in a database/cache and let the AI query that?**

===========> [
    We will query the Kubernetes API directly using a read-only ServiceAccount because it provides fresh data, leverages Kubernetes RBAC, avoids synchronization complexity, and is sufficient for a small-scale AI observability assistant. As the platform scales, we can introduce a watch-based cache to reduce API load while maintaining near real-time accuracy.
]

**What is a scrape target?**
============> [
    Any endpoint exposing metrics. 
    Examples:

Application	        Target
Node Exporter	    192.168.1.10:9100/metrics
kube-state-metrics	10.96.10.20:8080/metrics
Your Flask app	    10.244.1.5:5000/metrics

]

**How does Prometheus discover targets?**
============> [
    There sre several ways,
    1) Static config ------> YAML file in which mention the targets with ports then Prometheus always scrape this IPs
    2) Kubernetes svc discovery ----------> Prometheus talks to the Kubernetes API.
    Prometheus
      │
      ▼
Kubernetes API Server
      │
      ▼
List Pods and Services
      │
      ▼
Find labels and endpoints
      │
      ▼
Scrape metrics

    3) ServiceMonitor (used by Prometheus Operator) ---------> Instead of editing prometheus.yml, you create a Kubernetes resource.
        The Prometheus Operator watches these resources and updates Prometheus automatically.
        This is the standard approach when installing Prometheus with Helm.
]

**How are metrics stored?**
===========> [
    Every metric is stored as:

        metric_name
        labels
        timestamp
        value

Example:

http_requests_total{
  pod="demo-app-123",
  namespace="default",
  method="GET"
}

Timestamp:
10:00:01

Value:
150

Timestamp and val are TSDB ---------> Grafana uses this to draw graphs

]

**Think like a Platform Engineer**

Before deploying Prometheus, ask yourself:

   Where are my applications running?
   How will Prometheus discover them?
   Do they expose a /metrics endpoint?
   What labels should I use for grouping and querying?
   How often should Prometheus scrape them (15s, 30s, 60s)?
   
These design decisions are more important than the Helm installation itself.


