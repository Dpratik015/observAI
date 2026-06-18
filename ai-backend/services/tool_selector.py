#latest architecture, tool_selector.py is replaced by planner.py.
#✅ tool_selector.py = selects only the tool name
#✅ planner.py = selects the tool + extracts arguments

from clients.llm_client import generate


def select_tool(question: str):

    # Read tool selection prompt
    with open("prompts/tool_selector.txt", "r") as file:
        tool_prompt = file.read()

    # Build final prompt
    prompt = f"""
{tool_prompt}

User Question:
{question}
"""

    # Ask LLM to select the tool
    tool = generate(prompt)

    # Return tool name
    return tool.strip()