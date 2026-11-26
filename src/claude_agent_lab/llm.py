"""Thin wrapper around the Groq chat completions API."""

from groq import Groq

from claude_agent_lab.config import get_settings


def ask(prompt: str, system: str | None = None, max_tokens: int = 512) -> str:
    """Send a single user message to a Groq-hosted model and return the text reply.

    Args:
        prompt: The user message to send.
        system: Optional system prompt to steer the model's behavior.
        max_tokens: Maximum number of tokens to generate.

    Returns:
        The text content of the first response choice.
    """
    settings = get_settings()
    client = Groq(api_key=settings.groq_api_key)

    messages: list[dict[str, str]] = []
    if system is not None:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=settings.groq_model,
        max_tokens=max_tokens,
        messages=messages,
    )
    return response.choices[0].message.content or ""
