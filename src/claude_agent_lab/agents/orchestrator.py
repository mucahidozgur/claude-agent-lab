"""Orchestrator agent: routes a user query to the RAG engine or the MCP database."""

import json
import re

from claude_agent_lab import llm
from claude_agent_lab.mcp_server.client import execute_db_query
from claude_agent_lab.rag.engine import query_rag

ROUTING_SYSTEM_PROMPT = """
You are a routing agent. Your job is to classify the user's query and return ONLY a JSON object.

Rules:
- If the query is about company policies, vacation, sick leave, products, warranty, or general knowledge, use: {"tool": "knowledge_base"}
- If the query is about employees, specific people, names, roles, departments, or database records, use: {"tool": "database"}

Examples:
Query: "How many vacation days do I get?"
Output: {"tool": "knowledge_base"}

Query: "Who is the manager in Sales?"
Output: {"tool": "database"}

Query: "What is the warranty on the widget?"
Output: {"tool": "knowledge_base"}

Query: "Who works in the Tech department?"
Output: {"tool": "database"}
"""

_JSON_OBJECT = re.compile(r"\{[^{}]*\}")
_DEPARTMENTS = ("Tech", "Product", "Sales")


def _parse_tool(raw: str) -> str:
    """Extract the tool name from the router's JSON, defaulting to knowledge_base."""
    match = _JSON_OBJECT.search(raw)
    if match is None:
        return "knowledge_base"
    try:
        data = json.loads(match.group(0))
        tool = data["tool"]
    except (json.JSONDecodeError, KeyError, TypeError):
        return "knowledge_base"
    return tool if tool in ("database", "knowledge_base") else "knowledge_base"


def _sql_for(user_query: str) -> str:
    """Build a simple demo SQL query; filter by department when one is named."""
    lowered = user_query.lower()
    for department in _DEPARTMENTS:
        if department.lower() in lowered:
            return f"SELECT * FROM employees WHERE department = '{department}'"
    return "SELECT * FROM employees"


async def handle_query(user_query: str) -> str:
    """Route user_query to the right tool and return its answer."""
    raw = llm.ask(
        f"User query: {user_query}",
        system=ROUTING_SYSTEM_PROMPT,
        max_tokens=64,
    )
    tool = _parse_tool(raw)

    if tool == "database":
        return await execute_db_query(_sql_for(user_query))
    return query_rag(user_query)
