"""Initialize the demo SQLite database at data/demo.db (idempotent)."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "demo.db"


def main() -> None:
    """Drop and recreate the employees table, then seed it with dummy records."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DROP TABLE IF EXISTS employees")
        conn.execute(
            """
            CREATE TABLE employees (
                id INTEGER PRIMARY KEY,
                name TEXT,
                role TEXT,
                department TEXT
            )
            """
        )
        conn.executemany(
            "INSERT INTO employees (name, role, department) VALUES (?, ?, ?)",
            [
                ("Alice", "Engineer", "Tech"),
                ("Bob", "Designer", "Product"),
                ("Charlie", "Manager", "Sales"),
            ],
        )

    print(f"Initialized database at {DB_PATH}")


if __name__ == "__main__":
    main()
