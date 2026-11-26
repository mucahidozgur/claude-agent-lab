"""Eval harness: measure orchestrator answer quality against keyword expectations."""

import time
from typing import TypedDict

from claude_agent_lab.agents.orchestrator import handle_query


class TestCase(TypedDict):
    """One eval case: a query and the keyword its answer must contain."""

    query: str
    expected_keyword: str
    expected_source: str


TEST_CASES: list[TestCase] = [
    {
        "query": "What is the warranty on the SuperWidget?",
        "expected_keyword": "warranty",
        "expected_source": "knowledge_base",
    },
    {
        "query": "How many vacation days are allowed?",
        "expected_keyword": "20",
        "expected_source": "knowledge_base",
    },
    {
        "query": "Who is the Engineer in the Tech department?",
        "expected_keyword": "Alice",
        "expected_source": "database",
    },
    {
        "query": "What is the capital of France?",
        "expected_keyword": "does not contain",
        "expected_source": "knowledge_base",
    },
]


async def run_evals() -> None:
    """Run every test case, print per-case results, then a summary."""
    total = len(TEST_CASES)
    passed = 0

    for i, case in enumerate(TEST_CASES, start=1):
        query = case["query"]
        keyword = case["expected_keyword"]

        start = time.perf_counter()
        answer = await handle_query(query)
        elapsed = time.perf_counter() - start

        ok = keyword.lower() in answer.lower()
        passed += int(ok)

        verdict = "PASS" if ok else "FAIL"
        print(f"[{i}/{total}] [{verdict}] {query}")
        print(f"    expected source: {case['expected_source']}")
        print(f"    time: {elapsed:.2f}s")
        print(f"    answer: {answer}")
        print()

    print(f"Summary: {passed}/{total} passed")
