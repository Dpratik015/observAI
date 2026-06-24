import asyncio

from clients.mcp_client import MCPClient


async def main():

    client = MCPClient()

    print("\n===== AVAILABLE TOOLS =====\n")

    tools = await client.list_tools()

    print(tools)

    print("\n===== CALLING TOOL =====\n")

    result = await client.call_tool(

    "get_kubernetes_resource",

    {

        "resource_type": "pods",

        "namespace": "monitoring"

    }

)

    print(result)


asyncio.run(main())