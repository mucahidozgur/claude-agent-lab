"""Thin wrapper around the Anthropic Messages API."""

from anthropic import Anthropic

from claude_agent_lab.config import get_settings


def ask(prompt: str, system: str | None = None, max_tokens: int = 512) -> str:
    """Send a single user message to Claude and return the text reply.

    Args:
        prompt: The user message to send.
        system: Optional system prompt to steer the model's behavior.
        max_tokens: Maximum number of tokens to generate.

    Returns:
        The concatenated text of every text block in the response.
    """
    settings = get_settings()
    client = Anthropic(api_key=settings.anthropic_api_key)

    kwargs: dict[str, object] = {
        "model": settings.claude_model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system is not None:
        kwargs["system"] = system

    response = client.messages.create(**kwargs)
    return "".join(block.text for block in response.content if block.type == "text")
