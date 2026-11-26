"""End-to-end client test for the SQLite Explorer MCP server over stdio."""

import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CallToolResult

SERVER_ARGS = ["run", "python", "-m", "claude_agent_lab.mcp_server.server"]


def _text(result: CallToolResult) -> str:
    """Extract plain text from a tool result's content blocks."""
    parts = [
        block.text for block in result.content if getattr(block, "type", "") == "text"
    ]
    return "\n".join(parts)


async def main() -> None:
    """Spawn the MCP server over stdio and exercise both tools."""
    server_params = StdioServerParameters(command="uv", args=SERVER_ARGS)

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Available tools:")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")

            result = await session.call_tool("list_tables", {})
            print("list_tables ->", _text(result))

            result = await session.call_tool(
                "run_query",
                {"sql": "SELECT * FROM employees WHERE department = 'Tech'"},
            )
            print("run_query ->")
            print(_text(result))


if __name__ == "__main__":
    asyncio.run(main())
