from services.planner import create_plan

plan = create_plan("List of pods and services in namespace monitoring")

print(plan)