"""End-to-end test for the orchestrator: one RAG route, one database route."""

import asyncio

from dotenv import load_dotenv

from claude_agent_lab.agents.orchestrator import handle_query

QUERIES = [
    "How much vacation do I get?",
    "Who works in the Tech department?",
]


async def main() -> None:
    """Ask the orchestrator both demo questions and print the answers."""
    load_dotenv()
    for query in QUERIES:
        print(f"\nQ: {query}")
        print(f"A: {await handle_query(query)}")


if __name__ == "__main__":
    asyncio.run(main())
