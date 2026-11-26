"""SQLite Explorer: an MCP server exposing a demo database over stdio."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path

from mcp.server.fastmcp import FastMCP

DB_PATH = Path(__file__).resolve().parents[3] / "data" / "demo.db"

mcp = FastMCP("SQLite Explorer")


def _connect(read_only: bool = True) -> sqlite3.Connection:
    """Open the demo database; read-only by default so tools cannot write."""
    if read_only:
        conn = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
    else:
        conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@mcp.tool()
def list_tables() -> list[str]:
    """Return the names of all tables in the demo database."""
    with closing(_connect()) as conn:
        rows = conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
        ).fetchall()
    return [row["name"] for row in rows]


@mcp.tool()
def run_query(sql: str) -> str:
    """Execute a read-only SQL query against the demo database and return JSON rows."""
    if not sql.strip().upper().startswith("SELECT"):
        return "Error: only read-only SELECT queries are allowed."

    try:
        with closing(_connect()) as conn:
            rows = conn.execute(sql).fetchall()
    except sqlite3.Error as exc:
        return f"Error: {exc}"

    return json.dumps([dict(row) for row in rows], indent=2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
