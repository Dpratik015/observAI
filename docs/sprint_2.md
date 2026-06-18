**Sprint 2 – Telemetry Collection**


[ Sprint Goal ]

By the end of Sprint 2, you should be able to answer:

Is my application healthy?
What is its CPU usage?
How much memory is it using?
What logs has it generated?
How many requests has it served?

No AI yet.

------------------------------------------------------------------------------------------------------------------------------------------------------------------

Architecture After Sprint 2

                 Demo Application

                 │           │

            Metrics      Logs

                 │           │

                 ▼           ▼

          Prometheus      Loki

                 │           │

                 └─────┬─────┘

                       │

                    Grafana

-----------------------------------------------------------------------------------------------------------------------------------------------------------

**Sprint 2 Tasks**

**Task 1 – Deploy Prometheus**

Use Helm.

Learn:

What a scrape target is.
How Prometheus discovers targets.
How metrics are stored.

Question

How does Prometheus know which applications to scrape?

Think about this before deploying.
------------------------------------------------------------------------------------------------------------------------------------
Before deployment, answer this question:

How does Prometheus know which applications to scrape?

Imagine Prometheus as a student collecting exam papers.

It needs to know:

Which application exists?
Where is it running?
Which port exposes metrics?
Which endpoint provides metrics (usually /metrics)?

If it doesn't know these details, it cannot collect metrics.

**Prometheus Architecture**

                  +----------------+
                  |  Prometheus    |
                  +----------------+
                         |
          -------------------------------
          |             |               |
          ▼             ▼               ▼
      App A         Node Exporter   kube-state-metrics
   /metrics           /metrics         /metrics

Prometheus periodically sends an HTTP GET request:

GET http://<target-ip>:<port>/metrics

The application responds with metrics like:

http_requests_total 2500
cpu_usage_seconds_total 12.5
memory_usage_bytes 104857600

Prometheus stores these values in its time-series database.
------------------------------------------------------------------------------------------------------------------------------
In your Kind cluster

When you deploy your demo app:

Demo App Pod
       │
       │ exposes /metrics
       ▼
Service
       │
       ▼
ServiceMonitor
       │
       ▼
Prometheus
       │
       ▼
Time Series Database
       │
       ▼
Grafana

----------------------------------------------------------------------------------------------------------------------------------------------------------------

**Task 1 – Deploy Prometheus**

Use Helm.

Learn:

What a scrape target is.
How Prometheus discovers targets.
How metrics are stored.

Question

How does Prometheus know which applications to scrape?

Think about this before deploying.

=============> 

                 

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

script for app load :

while true
do
  curl http://localhost:8080
  sleep 1
done                                

-------------------------------------------------------------------------------------------------------------------------------------------------------------

Task 1 ----------> Deployed Prometheus using helm chart and exposed svc to port 9090

1)  helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
    helm repo add grafana https://grafana.github.io/helm-charts
    helm repo update

2) kubectl port-forward svc/monitoring-kube-prometheus-prometheus 9090:9090 -n monitoring

3) helm install monitoring prometheus-community/kube-prometheus-stack \
  -n monitoring

a) what a scrape target is?
b) how prometheus discovers targets?
c) how metrics are stored?

Task 2 -------------> Deployed Grafana using helm chart and exposed svc to port 3000

1) kubectl port-forward svc/monitoring-grafana 3000:80 -n monitoring

a) Login
b) Prometheus and Loki datasource is connected
c) execute simple query

Task 3 ------------> Deployed Loki using helm chart and exposed svc to port 3100

1) kubectl port-forward svc/loki 3100:3100 -n monitoring

a) Logs from application appears in loki

Task 4 --------------> Connect Loki & Prometheus to Grafana via datasources

                    Grafana
                  /          \
                 /            \
         Prometheus          Loki
              |                |
              |                |
          Metrics        Application Logs

Task 5 -------------> Create Dashboards
Task 6 ---------------> Generate Failures
