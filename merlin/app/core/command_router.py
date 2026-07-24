from __future__ import annotations

import re
import unicodedata


class CommandRouter:
    def __init__(self, config, memory, desktop, system, search, neural, plugins) -> None:
        self.config = config
        self.memory = memory
        self.desktop = desktop
        self.system = system
        self.search = search
        self.neural = neural
        self.plugins = plugins

    def handle(self, command: str) -> tuple[str, bool]:
        clean = command.strip()
        normalized = self._normalize(clean)
        self.memory.log_command(clean)

        if not normalized:
            return "Nao ouvi um comando valido.", False

        if normalized in {"ajuda", "comandos", "o que voce faz", "o que voce consegue fazer"}:
            return self._help_text(), False

        if normalized in {"status", "como voce esta", "como esta", "esta ai"}:
            return "Estou online, ouvindo e pronta para executar seus comandos.", False

        if normalized in {"quem e voce", "quem voce e", "se apresente"}:
            return "Sou Merlin, sua assistente pessoal no notebook, pronta para abrir programas, pesquisar e ajudar no que for preciso.", False

        if normalized in {"sair", "encerrar", "fechar merlin"}:
            return "Encerrando Merlin. Ate logo.", True

        plugin_response = self._run_plugins(clean)
        if plugin_response is not None:
            return plugin_response, False

        if normalized.startswith(("abrir site ", "abra o site ", "abra site ")):
            target = clean.split(" ", 2)[-1]
            return self.desktop.open_site(target), False

        if normalized in {"abrir navegador", "abra o navegador", "abre o navegador"}:
            return self.desktop.open_program("navegador"), False

        if normalized in {"fechar navegador", "feche o navegador", "fecha o navegador"}:
            return self.desktop.close_program("navegador"), False

        if normalized.startswith(("abrir ", "abra ", "abre ")):
            target = self._after_first_word(clean)
            return self.desktop.open_target(target), False

        if normalized.startswith(("fechar ", "fecha ", "feche ")):
            target = self._after_first_word(clean)
            return self.desktop.close_target(target), False

        if normalized.startswith(("buscar arquivos ", "procurar arquivos ", "search files ")):
            payload = self._after_first_word(self._after_first_word(clean))
            root, pattern = self._split_root_pattern(payload)
            return self.search.search_files(root, pattern), False

        if normalized.startswith(("pesquisar no google ", "pesquise no google ")):
            query = clean.split(" ", 3)[-1]
            return self.search.search_web(query), False

        if normalized.startswith(("pesquise ", "pesquisar ", "procure ", "buscar ", "busque ")):
            query = self._after_first_word(clean)
            return self.search.search_web(query), False

        if normalized.startswith(("listar ", "liste ")):
            target = self._after_first_word(clean)
            return self.system.list_directory(target), False

        if normalized.startswith(("ler ", "leia ")):
            target = self._after_first_word(clean)
            return self.system.read_file(target), False

        if normalized.startswith(("shell ", "terminal ")):
            shell_command = self._after_first_word(clean)
            return self.system.run_shell(shell_command), False

        if normalized.startswith(("anote ", "lembre ", "salve nota ")):
            note = self._after_first_word(clean)
            self.memory.save_note(note)
            return "Anotado.", False

        if normalized in {"historico", "mostrar historico"}:
            return self.memory.describe_history(), False

        if normalized in {"notas", "mostrar notas"}:
            return self.memory.describe_notes(), False

        if normalized in {"plugins", "mostrar plugins"}:
            return self._describe_plugins(), False

        if normalized in {"neural status", "status neural"}:
            return self.neural.status(), False

        if normalized.startswith(("neural executar ", "neural run ")):
            payload = self._after_first_word(self._after_first_word(clean))
            return self.neural.run(payload), False

        return "Nao reconheci esse comando ainda. Diga ajuda se quiser exemplos.", False

    def _help_text(self) -> str:
        return (
            "Voce pode dizer: abra o navegador, abra o vscode, abra o spotify, feche a calculadora, "
            "pesquise clima hoje, abrir site youtube.com, buscar arquivos C barra usuarios estrela ponto pdf, "
            "listar C barra usuarios, ler um arquivo, shell dir, notas, historico, plugins, status neural, quem e voce ou sair."
        )

    def _run_plugins(self, command: str) -> str | None:
        normalized = self._normalize(command)
        for plugin in self.plugins:
            if plugin.matches(normalized):
                return plugin.response
        return None

    def _describe_plugins(self) -> str:
        if not self.plugins:
            return "Nenhum plugin carregado."
        return "Plugins carregados: " + ", ".join(plugin.name for plugin in self.plugins)

    def _after_first_word(self, text: str) -> str:
        parts = text.split(maxsplit=1)
        return parts[1] if len(parts) > 1 else ""

    def _split_root_pattern(self, payload: str) -> tuple[str, str]:
        parts = payload.rsplit(" ", 1)
        if len(parts) == 2:
            return parts[0], parts[1]
        return str(self.config.base_dir), payload

    def _normalize(self, text: str) -> str:
        normalized = unicodedata.normalize("NFKD", text)
        ascii_text = "".join(ch for ch in normalized if not unicodedata.combining(ch)).lower().strip()
        return re.sub(r"\s+", " ", ascii_text)
