import json

from clients.llm_client import generate


def create_plan(question: str):

    with open("prompts/planner.txt", "r") as file:
        planner_prompt = file.read()

    prompt = f"""
{planner_prompt}

User Question:
{question}
"""

    response = generate(prompt)

    return json.loads(response)