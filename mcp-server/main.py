from mcp.server.fastmcp import FastMCP

from tools.hello import hello
from tools.kubernetes_tool import get_resource

mcp = FastMCP("Platform MCP")


@mcp.tool()
def say_hello():

    """
    Returns hello message.
    """

    return hello()

@mcp.tool()
def get_kubernetes_resource(
    resource_type: str,
    namespace: str = None
):
    """
    Retrieve Kubernetes resources.

    Supported resource types:

    - pods
    - services
    - deployments
    - namespaces
    - nodes
    """

    return get_resource(
        resource_type=resource_type,
        namespace=namespace
    )

if __name__ == "__main__":

    mcp.run()