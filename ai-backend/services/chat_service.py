#from clients.llm_client import generate
#from services.planner import create_plan
#from services.tool_executor import execute
#
#
#def chat(question):
#
#    plan = create_plan(question)
#
#    if plan["tool"] == "NO_TOOL":
#
#        with open("prompts/system.txt") as f:
#            system_prompt = f.read()
#
#        prompt = f"""
#{system_prompt}
#
#User Question:
#
#{question}
#"""
#
#        return generate(prompt)
#
#    tool_result = execute(plan)
#
#    prompt = f"""
#You are PlatformCopilot.
#
#Tool Result:
#
#{tool_result}
#
#User Question:
#
#{question}
#
#Answer naturally.
#"""
#
#    return generate(prompt)



# Multi tool call

#from clients.llm_client import generate
#
#from services.planner import create_plan
#from services.tool_executor import execute
#
#
#def chat(question):
#
#    plan = create_plan(question)
#
#    # No tool required
#    if plan["tools"][0]["tool"] == "NO_TOOL":
#
#        with open("prompts/system.txt") as f:
#            system_prompt = f.read()
#
#        prompt = f"""
#{system_prompt}
#
#User Question:
#
#{question}
#"""
#
#        return generate(prompt)
#
#    tool_results = []
#
#    # Execute all tools
#    for tool in plan["tools"]:
#
#        result = execute(tool)
#
#        tool_results.append(result)
#
#    prompt = f"""
#You are PlatformCopilot.
#
#Tool Results:
#
#{tool_results}
#
#User Question:
#
#{question}
#
#Generate a natural language response.
#"""
#
#    return generate(prompt)




#MCP



import asyncio

from clients.llm_client import generate
from clients.mcp_client import MCPClient

from services.planner import create_plan


async def chat(question):

    plan = create_plan(question)

    # No tool required
    if plan["tools"][0]["tool"] == "NO_TOOL":

        with open("prompts/system.txt") as f:
            system_prompt = f.read()

        prompt = f"""
{system_prompt}

User Question:

{question}
"""

        return generate(prompt)

    tool_results = []

    # Create MCP Client
    mcp_client = MCPClient()

    # Execute all tools through MCP
    for tool in plan["tools"]:

        result = await mcp_client.call_tool(
            tool["tool"],
            tool["arguments"]
        )

        tool_results.append(result)

    prompt = f"""
You are PlatformCopilot.

The following data comes from MCP tools.

Tool Results:

{tool_results}

User Question:

{question}

Use ONLY the tool results to answer.

Do not invent information.

Generate a natural language response.
"""

    return generate(prompt)


    print("\n===== PLAN =====")
    print(plan)
    
    print("\n===== MCP TOOL =====")
    print(tool["tool"])
    
    print("\n===== MCP RESULT =====")
    print(result)