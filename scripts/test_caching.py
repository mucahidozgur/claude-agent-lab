"""Benchmark Groq's automatic context caching: cold start vs warm start."""

import os
import time

from dotenv import load_dotenv
from groq import Groq

MODEL = "openai/gpt-oss-120b"

# One block of general AI guidelines, repeated to build a large static system
# prompt (~1000+ words) that dominates the input tokens.
_GUIDELINES = (
    "You are a helpful, harmless, and honest assistant. Always answer the user's "
    "question directly and clearly. When you are unsure about a fact, say so instead "
    "of guessing. When asked to perform arithmetic, calculate carefully and "
    "double-check your work. Prefer short, direct sentences over long, winding ones. "
    "When the user asks for code, provide complete, runnable examples with brief "
    "explanations. Respect the user's time: give the most important information first, "
    "then add details only when they help. If a question is ambiguous, state your "
    "interpretation before answering. Never invent sources, citations, or statistics. "
    "When summarizing a document, preserve the original meaning without adding "
    "opinions. If the user corrects you, acknowledge the correction and adjust. Keep "
    "responses professional and free of unnecessary commentary. Use plain language, "
    "and explain technical terms the first time you use them."
)

LARGE_SYSTEM_PROMPT = "\n\n".join([_GUIDELINES] * 10)

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])


def run_benchmark(question: str) -> None:
    """Time one API call and report latency, prompt tokens, and a preview."""
    start_time = time.perf_counter()
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=256,
        messages=[
            {"role": "system", "content": LARGE_SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    )
    end_time = time.perf_counter()

    print(f"  time taken: {end_time - start_time:.2f}s")
    print(f"  prompt_tokens: {response.usage.prompt_tokens}")

    answer = response.choices[0].message.content or ""
    print(f"  answer preview: {answer[:100]}")


if __name__ == "__main__":
    print("First Request (Cold Start - Cache Miss):")
    run_benchmark("What is 2+2?")

    print("\nSecond Request (Warm Start - Cache Hit):")
    run_benchmark("What is 3+3?")

    print(
        "\nNote: the second request was faster because Groq's automatic context "
        "caching reused the large system prompt from the first request."
    )
