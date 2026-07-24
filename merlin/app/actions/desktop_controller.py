from __future__ import annotations

import os
import subprocess
import unicodedata
import webbrowser
from pathlib import Path

try:
    import psutil
except ImportError:
    psutil = None

try:
    import pygetwindow as gw
except ImportError:
    gw = None


PROGRAMS = {
    "navegador": {
        "aliases": ["navegador", "browser", "opera", "opera gx", "internet"],
        "command": None,
        "processes": ["opera.exe"],
        "windows": ["Opera"],
    },
    "bloco de notas": {
        "aliases": ["bloco de notas", "notepad"],
        "command": "notepad",
        "processes": ["notepad.exe"],
        "windows": ["Bloco de Notas", "Notepad"],
    },
    "calculadora": {
        "aliases": ["calculadora", "calc"],
        "command": "calc",
        "processes": ["calculatorapp.exe"],
        "windows": ["Calculadora"],
    },
    "explorador": {
        "aliases": ["explorador", "explorer", "arquivos", "gerenciador de arquivos"],
        "command": "explorer",
        "processes": ["explorer.exe"],
        "windows": ["Explorador de Arquivos", "File Explorer"],
    },
    "vscode": {
        "aliases": ["vscode", "visual studio code", "code"],
        "command": "code",
        "processes": ["code.exe"],
        "windows": ["Visual Studio Code"],
    },
    "spotify": {
        "aliases": ["spotify"],
        "command": "start spotify",
        "processes": ["spotify.exe"],
        "windows": ["Spotify"],
    },
    "discord": {
        "aliases": ["discord"],
        "command": "start discord",
        "processes": ["discord.exe"],
        "windows": ["Discord"],
    },
}


class DesktopController:
    def __init__(self, config) -> None:
        self.config = config
        PROGRAMS["navegador"]["command"] = config.browser_command

    def open_target(self, target: str) -> str:
        target = self._strip_articles(target)
        program = self._find_program(target)
        if program:
            return self.open_program(program)

        if target.startswith(("http://", "https://")):
            webbrowser.open(target)
            return f"Abrindo {target}."

        path = Path(target)
        if path.exists():
            os.startfile(str(path))  # type: ignore[attr-defined]
            return f"Abrindo {path}."

        try:
            subprocess.Popen(target, shell=True)
            return f"Tentei abrir {target}."
        except OSError:
            return "Nao consegui abrir esse alvo."

    def open_site(self, target: str) -> str:
        target = self._strip_articles(target)
        if not target:
            return "Diga qual site voce quer abrir."
        if not target.startswith(("http://", "https://")):
            target = f"https://{target}"
        webbrowser.open(target)
        return f"Abrindo o site {target}."

    def open_program(self, program: str) -> str:
        data = PROGRAMS[program]
        if self._program_is_open(program):
            if self._focus_program(program):
                return f"{program.capitalize()} ja estava aberto e eu trouxe para frente."
            return f"{program.capitalize()} ja estava aberto."
        os.system(str(data["command"]))
        return f"Abrindo {program}."

    def close_target(self, target: str) -> str:
        target = self._strip_articles(target)
        program = self._find_program(target)
        if not program:
            return "Nao encontrei esse programa para fechar."
        return self.close_program(program)

    def close_program(self, program: str) -> str:
        killed = False
        for process in PROGRAMS[program]["processes"]:
            result = subprocess.run(
                f'taskkill /f /im "{process}"',
                shell=True,
                capture_output=True,
                text=True,
            )
            if result.returncode == 0:
                killed = True
        if killed:
            return f"Fechando {program}."
        return f"{program} nao parecia estar aberto."

    def _find_program(self, spoken_name: str) -> str | None:
        normalized_target = self._normalize(spoken_name)
        for program_name, data in PROGRAMS.items():
            aliases = [self._normalize(alias) for alias in data["aliases"]]
            if normalized_target in aliases:
                return program_name
        return None

    def _program_is_open(self, program_name: str) -> bool:
        if psutil is None:
            return False
        process_names = [proc.lower() for proc in PROGRAMS[program_name]["processes"]]
        for proc in psutil.process_iter(["name"]):
            try:
                current = (proc.info.get("name") or "").lower()
            except Exception:
                current = ""
            if current in process_names:
                return True
        return False

    def _focus_program(self, program_name: str) -> bool:
        if gw is None:
            return False
        for title in PROGRAMS[program_name]["windows"]:
            windows = gw.getWindowsWithTitle(title)
            if not windows:
                continue
            try:
                windows[0].activate()
                return True
            except Exception:
                continue
        return False

    def _strip_articles(self, text: str) -> str:
        parts = text.strip().split()
        if parts and self._normalize(parts[0]) in {"o", "a", "os", "as", "um", "uma"}:
            return " ".join(parts[1:])
        return text.strip()

    def _normalize(self, text: str) -> str:
        normalized = unicodedata.normalize("NFKD", text)
        return "".join(ch for ch in normalized if not unicodedata.combining(ch)).lower().strip()
