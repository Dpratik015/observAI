**Sprint 1 – Telemetry Generation**


🧠 Learning Objective

Today you're learning a fundamental principle:

**Observability starts with instrumentation and telemetry generation—not dashboards.**

Many beginners install Grafana first.

Experienced engineers first ask:

**"What data am I collecting, and how is it generated?"**


📁 Deliverables

By the end of Sprint 1, you should have:

✅ Kind cluster running
✅ Sample application deployed
✅ Application accessible
✅ Logs being generated
✅ Traffic being generated
✅ Clean Git repository structure

-----------------------------------------------------------------------------------------------------------------------------------------------------------


[
    Your first milestone should be very small.

[Goal]

Build a local environment where AI can answer:

"Show me cluster health."
"List failed pods."
"Summarize logs of pod X."
"Show CPU and memory usage of deployment Y."

No RAG.
No MCP.
No agents.

Just LLM + tool calling + Kubernetes + Prometheus + Loki.

]


================================================================================================================================================================



📋 Tasks

Task 1 – Create the Repository

platform-copilot/

├── app/
├── kubernetes/
├── monitoring/
├── ai/
├── docs/
├── scripts/
└── README.md
Why?

From day one, keep code organized.

----------------------------------------------------------------------------------------------------------------------------------------------------------------------

Task 2 – Create a Local Kubernetes Cluster

Choose Kind.

Why Kind?
Lightweight
Fast
Easy to recreate
Ideal for local development
Easy integration with Docker

Question for you:

Can you create a Kind cluster successfully?

-----------------------------------------------------------------------------------------------------------------------------------------------------------

Task 3 – Deploy a Sample Application

Don't build one yet.

Use a simple demo app that:

Exposes an HTTP endpoint
Generates logs
Generates traffic
Returns 200 responses

Later we'll replace it with our own application.


============> 1) created app  ---------- created app.py and Dockerfile
              2) Build docker image -------- docker build -t demo-app:v1 .
              3) upload it to kind --------- kind load docker-image demo-app:v1
              4) deploy to k8s -------------- Created deployment and svc
              5) Expose svc ---------------- kubectl port-forward svc/demo-app 8080:80
        

              Browser
http://localhost:8080
          │
          ▼
kubectl port-forward
          │
          ▼
Service:80
          │
          ▼
Pod:5000
          │
          ▼
Flask app
----------------------------------------------------------------------------------------------------------------------------------------------------------------

**Sprint 1 Review**

Deliverables

Task	Status

Repository structure	✅
Kind cluster	✅
Demo application	✅
Docker image built	✅
Image loaded into Kind	✅
Deployment created	✅
Service exposed	✅
Log generation	✅
Traffic generation	✅
Resource generation	✅
Sprint Result

Approved ✅

**What You Actually Built**

Many people think they built an observability platform after installing Grafana.

You have actually built the first layer:

Application
      │
      ▼
Telemetry Generation
      │
      ▼
(Next Sprint)
Telemetry Collection