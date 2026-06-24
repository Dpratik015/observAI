from services.agent import run_agent

answer = run_agent(
    "Loki is down. How do I recover it?"
)

print("\nFinal Answer:\n")
print(answer)