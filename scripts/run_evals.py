"""Run the eval harness against the orchestrator."""

import asyncio

from dotenv import load_dotenv

from claude_agent_lab.evals.harness import run_evals


async def main() -> None:
    """Load environment variables and run all eval cases."""
    load_dotenv()
    await run_evals()


if __name__ == "__main__":
    asyncio.run(main())
