"""End-to-end smoke test: one real API call that must answer SMOKE_OK."""

import sys

from dotenv import load_dotenv

from claude_agent_lab import config, llm


def main() -> int:
    """Run the smoke test. Returns 0 on success, 1 if the reply is wrong."""
    load_dotenv()

    settings = config.get_settings()
    print(f"Model: {settings.claude_model}")

    response = llm.ask("Reply with exactly: SMOKE_OK")
    print(f"Response: {response}")

    return 0 if "SMOKE_OK" in response else 1


if __name__ == "__main__":
    sys.exit(main())
