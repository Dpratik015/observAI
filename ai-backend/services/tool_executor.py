#from tools.kubernetes_tool import get_resource
#
#
#def execute(plan):
#
#    tool = plan["tool"]
#
#    arguments = plan["arguments"]
#
#    if tool == "get_resource":
#
#        return get_resource(**arguments)
#
#    return None

#from tools.kubernetes_tool import get_resource
#from services.rag_service import search
#
#
#def execute(tool_plan):
#
#    tool = tool_plan["tool"]
#
#    arguments = tool_plan["arguments"]
#
#    if tool == "get_resource":
#
#        return get_resource(**arguments)
#
#    if tool == "search_rag":
#
#        return search(**arguments)
#
#    return None


# NO NEED AFTER MCP

from tools.registry import TOOLS


def execute(plan):

    tool_name = plan["tool"]

    arguments = plan["arguments"]

    if tool_name not in TOOLS:

        return f"Unknown tool: {tool_name}"

    tool = TOOLS[tool_name]

    valid_arguments = {}

    for parameter in tool["parameters"]:

        if parameter in arguments:

            valid_arguments[parameter] = arguments[parameter]

    return tool["function"](**valid_arguments)