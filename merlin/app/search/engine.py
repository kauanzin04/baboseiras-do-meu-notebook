from __future__ import annotations

import webbrowser
from pathlib import Path


class SearchEngine:
    def __init__(self, config) -> None:
        self.config = config

    def search_web(self, query: str) -> str:
        query = query.strip()
        if not query:
            return "Diga o que voce quer pesquisar."
        webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
        return f"Pesquisando por {query} no {self.config.browser_name}."

    def search_files(self, root: str, pattern: str) -> str:
        base = Path(root)
        if not base.exists() or not base.is_dir():
            return "Nao encontrei essa pasta base para busca."
        matches = list(base.rglob(pattern))[:15]
        if not matches:
            return "Nao encontrei arquivos com esse padrao."
        names = ", ".join(str(item) for item in matches)
        return f"Encontrei: {names}."
