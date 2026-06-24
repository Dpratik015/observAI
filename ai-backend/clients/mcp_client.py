import asyncio

from mcp import ClientSession, StdioServerParameters, stdio_client


class MCPClient:

    def __init__(self):

        self.server = StdioServerParameters(

            command="python3",

            args=["../mcp-server/main.py"]

        )

    async def list_tools(self):

        async with stdio_client(self.server) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                tools = await session.list_tools()

                return tools

    async def call_tool(self, tool_name, arguments):

        async with stdio_client(self.server) as (read, write):

            async with ClientSession(read, write) as session:

                await session.initialize()

                result = await session.call_tool(

                    tool_name,

                    arguments

                )

                return result