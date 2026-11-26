# Multi-Agent Orchestrator with MCP, RAG, and Evals

**claude-agent-lab** is a minimal but production-shaped multi-agent system in Python 3.11+.
Every user query enters through a single Orchestrator Agent that dynamically routes it to the
right backend: a Retrieval-Augmented Generation (RAG) pipeline over ChromaDB for unstructured
knowledge, or a Model Context Protocol (MCP) server over SQLite for structured data. Quality
is continuously measured by an automated eval harness built to catch hallucinations, and a
caching benchmark demonstrates real latency wins on large system prompts.

> **Provider note:** While initially designed for the Claude API, the LLM provider is
> abstracted behind a single `llm.ask()` wrapper and currently powered by Groq
> (`openai/gpt-oss-120b`) for high-speed, low-latency execution. Swapping providers means
> touching two files (`config.py`, `llm.py`) — nothing else in the stack knows which vendor
> is on the other end.

## What this project demonstrates

- **Dynamic tool routing via an Orchestrator Agent** — an LLM-powered router that classifies
  each query and dispatches it to the correct backend, with graceful fallback when the
  router's JSON output is malformed.
- **Model Context Protocol (MCP) server implementation** — a custom FastMCP server exposing
  read-only SQLite tools (`list_tables`, `run_query`) over stdio, plus a reusable async
  client consumed by the orchestrator.
- **RAG pipeline with source citations** — sentence-based chunking into a persistent
  ChromaDB collection, top-k retrieval, and grounded answers that cite their source file.
- **Automated Eval Harness** — keyword-graded test cases that measure answer accuracy and
  guard against hallucination (e.g., refusing out-of-domain questions instead of guessing).
- **Context Caching Benchmark** — a cold-start vs. warm-start latency comparison over a
  ~1,350-word system prompt, demonstrating Groq's automatic context caching in real numbers.

## Architecture

```
                         User query
                              │
                              ▼
                   ┌─────────────────────┐
                   │  Orchestrator Agent │  agents/orchestrator.py
                   │  (LLM JSON routing) │
                   └─────────┬───────────┘
           {"tool":          │          {"tool":
        "knowledge_base"}    │           "database"}
                ┌────────────┴────────────┐
                ▼                         ▼
   ┌───────────────────────┐   ┌───────────────────────┐
   │      RAG Pipeline     │   │  MCP Server (SQLite)  │
   │  ChromaDB + citations │   │  FastMCP over stdio   │
   │   rag/engine.py       │   │  mcp_server/server.py │
   └───────────┬───────────┘   └───────────┬───────────┘
               └─────────────┬─────────────┘
                             ▼
                   ┌─────────────────────┐
                   │    llm.ask()        │
                   │    Groq API         │
                   └─────────────────────┘
```

## Quickstart

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```powershell
# 1. Install dependencies
uv sync --extra dev

# 2. Configure your API key
Copy-Item .env.example .env   # then paste your real GROQ_API_KEY into .env

# 3. Smoke test the LLM connection
uv run python scripts/smoke_test.py

# 4. Set up the demo database and verify the MCP server
uv run python scripts/init_db.py
uv run python scripts/test_mcp_client.py

# 5. Ingest documents and test RAG (first run downloads Chroma's embedding model, ~80 MB)
uv run python scripts/test_rag.py

# 6. Run the end-to-end orchestrator
uv run python scripts/test_orchestrator.py

# 7. Measure quality with the eval harness
uv run python scripts/run_evals.py

# 8. Compare cold vs. warm latency with the caching benchmark
uv run python scripts/test_caching.py
```

## Project structure

```
claude-agent-lab/
├── README.md
├── pyproject.toml
├── .env.example
├── .gitignore
├── data/
│   ├── .gitkeep
│   └── docs/
│       ├── company_policy.txt
│       └── product_info.txt
├── scripts/
│   ├── dev.ps1
│   ├── init_db.py
│   ├── run_evals.py
│   ├── smoke_test.py
│   ├── test_caching.py
│   ├── test_mcp_client.py
│   ├── test_orchestrator.py
│   └── test_rag.py
├── src/
│   └── claude_agent_lab/
│       ├── __init__.py
│       ├── config.py
│       ├── llm.py
│       ├── agents/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   └── orchestrator.py
│       ├── memory/
│       │   └── __init__.py
│       ├── rag/
│       │   ├── __init__.py
│       │   └── engine.py
│       ├── mcp_server/
│       │   ├── __init__.py
│       │   ├── client.py
│       │   └── server.py
│       └── evals/
│           ├── __init__.py
│           └── harness.py
└── tests/
    └── test_smoke.py
```

## Roadmap

- [x] Orchestrator + specialist agents
- [x] RAG pipeline with citations (ChromaDB)
- [x] Custom MCP server (SQLite over stdio)
- [x] Eval harness
- [x] Context caching benchmark (Groq)
- [ ] Shared memory layer (`src/claude_agent_lab/memory/`)

## License

MIT
