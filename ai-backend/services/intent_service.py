from clients.llm_client import generate


def detect_intent(question: str):

    with open("prompts/intent.txt", "r") as file:
        intent_prompt = file.read()

    prompt = f"""
{intent_prompt}

User Question:
{question}
"""

    intent = generate(prompt)

    return intent.strip()