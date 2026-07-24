from __future__ import annotations

import sqlite3
from pathlib import Path


class MemoryStore:
    def __init__(self, data_dir: Path) -> None:
        self.db_path = data_dir / "merlin.db"
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY AUTOINCREMENT, command TEXT NOT NULL)"
            )
            conn.execute(
                "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, note TEXT NOT NULL)"
            )

    def log_command(self, command: str) -> None:
        with self._connect() as conn:
            conn.execute("INSERT INTO history (command) VALUES (?)", (command,))

    def save_note(self, note: str) -> None:
        with self._connect() as conn:
            conn.execute("INSERT INTO notes (note) VALUES (?)", (note,))

    def describe_history(self) -> str:
        with self._connect() as conn:
            rows = conn.execute("SELECT command FROM history ORDER BY id DESC LIMIT 5").fetchall()
        if not rows:
            return "Ainda nao ha historico."
        return "Historico recente: " + ", ".join(row[0] for row in rows)

    def describe_notes(self) -> str:
        with self._connect() as conn:
            rows = conn.execute("SELECT note FROM notes ORDER BY id DESC LIMIT 5").fetchall()
        if not rows:
            return "Ainda nao ha notas salvas."
        return "Notas salvas: " + ", ".join(row[0] for row in rows)
