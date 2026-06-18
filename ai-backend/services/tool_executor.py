from tools.kubernetes_tool import get_resource


def execute(plan):

    tool = plan["tool"]

    arguments = plan["arguments"]

    if tool == "get_resource":

        return get_resource(**arguments)

    return None