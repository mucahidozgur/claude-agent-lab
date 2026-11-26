# claude-agent-lab

A minimal but production-shaped multi-agent system built on the Anthropic Claude API.
It shows how the pieces of a real agent stack fit together — routing, memory, retrieval,
evaluation, tool servers, and cost measurement — without framework bloat.

## What this project demonstrates

1. **Orchestrator agent** — a router that picks the right specialist agent for each request.
2. **Shared memory layer** — persistent, cross-agent working memory.
3. **RAG pipeline** — retrieval-augmented generation with source citations.
4. **Eval harness** — repeatable prompt/response quality checks.
5. **Custom MCP server** — a Model Context Protocol server exposing project tools.
6. **Prompt-caching cost benchmark** — measures tokens and cost with and without caching.

## Architecture

```
User request
     │
     ▼
Orchestrator ──▶ Specialist agents (BaseAgent)
     │                │
     ▼                ▼
Shared memory ◀── RAG pipeline (ChromaDB + citations)
     │
     ▼
Claude API (llm.ask) ◀── MCP server
     │
     ▼
Evals + caching benchmark
```

## Quickstart

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```powershell
uv sync --extra dev
Copy-Item .env.example .env   # then edit .env and paste your real API key
uv run python scripts/smoke_test.py
```

## Project structure

```
claude-agent-lab/
├── README.md
├── pyproject.toml
├── .env.example
├── .gitignore
├── data/
│   └── .gitkeep
├── scripts/
│   ├── dev.ps1
│   └── smoke_test.py
├── src/
│   └── claude_agent_lab/
│       ├── __init__.py
│       ├── config.py
│       ├── llm.py
│       ├── agents/
│       │   ├── __init__.py
│       │   └── base.py
│       ├── memory/
│       │   └── __init__.py
│       ├── rag/
│       │   └── __init__.py
│       ├── mcp_server/
│       │   └── __init__.py
│       └── evals/
│           └── __init__.py
└── tests/
    └── test_smoke.py
```

## Roadmap

- [ ] Orchestrator + specialist agents (`src/claude_agent_lab/agents/`)
- [ ] Shared memory layer (`src/claude_agent_lab/memory/`)
- [ ] RAG pipeline with citations (`src/claude_agent_lab/rag/`)
- [ ] Eval harness (`src/claude_agent_lab/evals/`)
- [ ] Custom MCP server (`src/claude_agent_lab/mcp_server/`)
- [ ] Prompt-caching cost benchmark

## License

MIT
