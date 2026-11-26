"""Async helper for running SQL queries against the SQLite Explorer MCP server."""

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import CallToolResult

SERVER_ARGS = ["run", "python", "-m", "claude_agent_lab.mcp_server.server"]


def _text(result: CallToolResult) -> str:
    """Extract plain text from a tool result's content blocks."""
    return "\n".join(
        block.text for block in result.content if getattr(block, "type", "") == "text"
    )


async def execute_db_query(sql: str) -> str:
    """Spawn the MCP server over stdio and run one SQL query, returning its text output."""
    server_params = StdioServerParameters(command="uv", args=SERVER_ARGS)

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool("run_query", {"sql": sql})
            return _text(result)
