#import json
#import re
#
#from clients.llm_client import generate
#from services.tool_executor import execute
#from tools.registry import TOOLS
#
#def extract_json(text):
#
#    match = re.search(r'\{.*\}', text, re.DOTALL)
#
#    if match:
#
#        return match.group(0)
#
#    raise Exception("No JSON found")
#
#def get_tool_prompt():
#
#    prompt = ""
#
#    for name, tool in TOOLS.items():
#
#        prompt += f"""
#Tool Name:
#{name}
#
#Description:
#{tool['description']}
#
#Allowed Parameters:
#"""
#
#        for parameter in tool["parameters"]:
#
#            prompt += f"- {parameter}\n"
#
#    return prompt
#
#
#def build_prompt(question, history):
#
#    return f"""
#You are an AI Platform Engineer Agent.
#
#Your job is to solve the user's problem step by step.
#
#Available Tools:
#
#{get_tool_prompt()}
#
#Rules:
#
#1. ONLY use tools listed above.
#2. NEVER invent a new tool.
#3. NEVER invent new parameters.
#4. If enough information is available, return FINAL.
#5. Otherwise return CALL_TOOL.
#
#History:
#
#{history}
#
#User Question:
#
#{question}
#
#Return ONLY valid JSON.
#
#Example:
#
#{{
#    "action":"CALL_TOOL",
#    "tool":"get_resource",
#    "arguments":{{
#        "resource_type":"pods",
#        "namespace":"monitoring"
#    }}
#}}
#
#OR
#
#{{
#    "action":"FINAL",
#    "answer":"..."
#}}
#"""
#
#
#def run_agent(question):
#
#    history = []
#
#    max_iterations = 5
#
#    for i in range(max_iterations):
#
#        prompt = build_prompt(question, history)
#
#        response = generate(prompt)
#
#        print("\n============================")
#        print(f"Iteration {i+1}")
#        print("============================")
#        print(response)
#
#        json_text = extract_json(response)
#        decision = json.loads(json_text)
#
#        if decision["action"] == "FINAL":
#
#            return decision["answer"]
#
#        tool_result = execute(decision)
#
#        history.append({
#
#            "tool": decision["tool"],
#
#            "arguments": decision["arguments"],
#
#            "result": tool_result
#
#        })
#
#    return "Agent stopped after maximum iterations."


#---------------------------------------
# with planner instaed of LLM for iteration


from services.planner import create_plan
from services.tool_executor import execute
from clients.llm_client import generate


def run_agent(question):

    history = []

    max_iterations = 5

    for i in range(max_iterations):

        print(f"\n========== Iteration {i+1} ==========\n")

        plan = create_plan(question)

        print("Plan:")
        print(plan)

        if plan["tools"][0]["tool"] == "NO_TOOL":

            prompt = f"""
History:

{history}

User Question:

{question}

Answer naturally.
"""

            return generate(prompt)

        tool_results = []

        for tool in plan["tools"]:

            result = execute(tool)

            tool_results.append(result)

            history.append({

                "tool": tool,

                "result": result

            })

        prompt = f"""
You are PlatformCopilot.

The following information comes from executed tools.

It is factual and represents the current state of the system.

Tool Results:

{history}

User Question:

{question}

Do NOT suggest calling tools again.

Do NOT ask to check anything already present in Tool Results.

Use ONLY the Tool Results to answer.

If information is missing, explicitly say what is missing.

Generate a final answer.
"""

        answer = generate(prompt)

        return answer

    return "Maximum iterations reached."

