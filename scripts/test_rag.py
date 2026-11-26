"""End-to-end test for the RAG pipeline: ingest docs, then ask two questions."""

import sys

from dotenv import load_dotenv

from claude_agent_lab.rag.engine import ingest_docs, query_rag

QUESTIONS = [
    "How many vacation days do I get?",
    "How much does the SuperWidget cost and what is its warranty?",
]


def main() -> int:
    """Ingest the sample documents and print grounded answers for both questions."""
    load_dotenv()

    ingest_docs("data/docs/")

    for question in QUESTIONS:
        print(f"\nQ: {question}")
        print(f"A: {query_rag(question)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
