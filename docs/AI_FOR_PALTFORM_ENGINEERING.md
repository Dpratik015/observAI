[ **Concepts to learn with AI** ]

LLM Basics
Prompt Engineering
Tool Calling
Function Calling
Context Engineering


-------------------------------------------------------------------------------------------------------------------------------------------------------------------

[ **Template to learn each concept** ]

## Concept

Context Window

---

### Definition

Maximum information an LLM can process.

---

### Why It Exists

Models have limited memory.

---

### Why It Matters

Can't send 100 MB logs.

---

### PlatformCopilot Example

Loki → Filter → Compress → LLM

---

### Demo

Implemented with sample logs.

---

### Mistakes

Sending raw logs.

---

### Interview Question

Why is context engineering important?

---

### My Explanation

(Write in your own words.)

---------------------------------------------------------------------------------------------------------------------------------------------------------------------

[**0. LLM**]

AI backend - The AI Backend orchestrates multiple APIs and tools, collects relevant data, builds context, and sends that context to the LLM for reasoning.

Think of AI Backend as an API Gateway + Orchestrator
                    User
                      │
                      ▼
            AI Backend (Orchestrator)
                      │
      ┌───────────────┼────────────────┐
      ▼               ▼                ▼
 Kubernetes API   Prometheus API   Loki API
      │               │                │
      └───────────────┼────────────────┘
                      ▼
             Context Builder
                      ▼
                    LLM
                      ▼
                  Response

The backend is responsible for coordination, not intelligence.

The LLM is responsible for reasoning, not data collection.

🔥 The Golden Rule

For the entire project, remember this:

Component	Responsibility
AI Backend	Collects data, calls APIs, builds context, orchestrates workflow
LLM	Reasons over context and generates explanations
Kubernetes/Prometheus/Loki	Provide live telemetry
User	Asks questions in natural language

-------------------------------------------------------------------------------------------------------------------------------------------------------------------
Interview Questions

Q1.What is an LLM?

Answer:

An LLM is a machine learning model trained on large amounts of text that generates language by predicting the next token based on the provided context.

Q2.Why do we need an LLM in PlatformCopilot?

Answer:

Because raw telemetry is difficult to interpret. The LLM converts metrics, logs, and Kubernetes state into human-readable explanations, summaries, and troubleshooting guidance.

Q3.Can an LLM directly monitor Kubernetes?

Answer:

No. The LLM requires external tools or APIs to retrieve live cluster information.

[
   **Technical Lead Challenge**

Before we move to the next concept (Tokens), answer this question:

If the LLM cannot access your Kubernetes cluster directly, who should be responsible for collecting the live data and preparing it before it reaches the LLM, and why is that a better design?

]

---------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Building LLM**

1) Which LLM provider do you want to use?
==========> Choosing ollama as it local provider and not req intarnet and all and also trying to understand AI engineering.

            WHY?

            You'll understand model management.
            No API costs while experimenting.
            Easy to switch models.
            Later we can replace it with OpenAI without changing much if we design the backend properly.

