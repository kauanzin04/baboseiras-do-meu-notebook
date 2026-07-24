from __future__ import annotations

import threading

from app.actions.desktop_controller import DesktopController
from app.actions.system_actions import SystemActions
from app.core.command_router import CommandRouter
from app.core.config import MerlinConfig, load_config
from app.memory.store import MemoryStore
from app.neural.registry import NeuralRegistry
from app.plugins.loader import PluginLoader
from app.search.engine import SearchEngine
from app.voice.interface import VoiceAssistant


class MerlinApp:
    def __init__(self, config: MerlinConfig | None = None) -> None:
        self.config = config or load_config()
        self.memory = MemoryStore(self.config.data_dir)
        self.voice = VoiceAssistant(wake_word=self.config.voice_wake_word)
        self.desktop = DesktopController(self.config)
        self.system = SystemActions(self.config)
        self.search = SearchEngine(self.config)
        self.neural = NeuralRegistry(self.config)
        self.plugins = PluginLoader(self.config).load_plugins()
        self.router = CommandRouter(
            config=self.config,
            memory=self.memory,
            desktop=self.desktop,
            system=self.system,
            search=self.search,
            neural=self.neural,
            plugins=self.plugins,
        )
        self._stop_event = threading.Event()

    def run(self) -> None:
        self.voice.speak(
            "Ola. Eu sou a Merlin. Sistema pronto. Diga Merlin seguido do comando ou digite no terminal."
        )

        voice_thread = threading.Thread(target=self._run_voice_loop, name="merlin-voice", daemon=True)
        voice_thread.start()

        try:
            self._run_text_loop()
        finally:
            self._stop_event.set()
            voice_thread.join(timeout=2)

    def _run_voice_loop(self) -> None:
        while not self._stop_event.is_set():
            heard = self.voice.listen_once()
            if heard is None:
                continue
            if heard.command_text is None:
                continue
            if not heard.command_text.strip():
                self.voice.speak("Estou ouvindo.")
                continue

            response, should_exit = self.router.handle(heard.command_text)
            self.voice.speak(response)
            if should_exit:
                self._stop_event.set()
                break

    def _run_text_loop(self) -> None:
        while not self._stop_event.is_set():
            try:
                typed = input("merlin> ").strip()
            except (EOFError, KeyboardInterrupt):
                self._stop_event.set()
                break

            if not typed:
                continue

            response, should_exit = self.router.handle(typed)
            print(f"Merlin: {response}")
            if should_exit:
                self._stop_event.set()
                break


def run_merlin() -> None:
    MerlinApp().run()
