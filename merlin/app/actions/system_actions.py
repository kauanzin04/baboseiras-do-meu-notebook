from __future__ import annotations

import subprocess
from pathlib import Path


BLOCKED = {"del ", "rmdir ", "remove-item", "format ", "shutdown"}


class SystemActions:
    def __init__(self, config) -> None:
        self.config = config

    def list_directory(self, target: str) -> str:
        path = Path(target.strip() or Path.cwd())
        if not path.exists() or not path.is_dir():
            return "Nao encontrei essa pasta."
        items = sorted(path.iterdir(), key=lambda item: (not item.is_dir(), item.name.lower()))[:15]
        if not items:
            return "A pasta esta vazia."
        names = ", ".join(item.name for item in items)
        return f"Encontrei nesta pasta: {names}."

    def read_file(self, target: str) -> str:
        path = Path(target.strip())
        if not path.exists() or not path.is_file():
            return "Nao encontrei esse arquivo."
        try:
            text = path.read_text(encoding="utf-8")[:500]
        except Exception:
            return "Nao consegui ler esse arquivo como texto."
        return text if text else "O arquivo esta vazio."

    def run_shell(self, command: str) -> str:
        lowered = f" {command.lower()} "
        if any(token in lowered for token in BLOCKED):
            return "Bloqueei esse comando por seguranca."
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=15)
        except Exception as exc:
            return f"Nao consegui executar o comando: {exc}"
        output = (result.stdout or result.stderr).strip()
        return output or f"Comando finalizado com codigo {result.returncode}."
