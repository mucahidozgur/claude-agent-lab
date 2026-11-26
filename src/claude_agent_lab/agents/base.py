"""Minimal agent abstraction shared by all specialists."""

from abc import ABC

from claude_agent_lab import llm


class BaseAgent(ABC):
    """A named agent with a system prompt and a single-turn run() method."""

    def __init__(self, name: str, system_prompt: str) -> None:
        self.name = name
        self.system_prompt = system_prompt

    def run(self, user_input: str) -> str:
        """Answer user_input via the LLM, steered by this agent's system prompt."""
        return llm.ask(user_input, system=self.system_prompt)
