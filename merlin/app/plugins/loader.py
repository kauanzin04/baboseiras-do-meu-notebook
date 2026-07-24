from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class LoadedPlugin:
    name: str
    trigger: str
    response: str

    def matches(self, command: str) -> bool:
        return command.startswith(self.trigger)


class PluginLoader:
    def __init__(self, config) -> None:
        self.config = config

    def load_plugins(self) -> list[LoadedPlugin]:
        plugins_dir = Path(self.config.plugins_dir)
        plugins_dir.mkdir(parents=True, exist_ok=True)
        plugins: list[LoadedPlugin] = []
        for manifest in plugins_dir.glob("*/plugin.json"):
            try:
                data = json.loads(manifest.read_text(encoding="utf-8"))
            except Exception:
                continue
            plugins.append(
                LoadedPlugin(
                    name=str(data.get("name", manifest.parent.name)),
                    trigger=str(data.get("trigger", "")),
                    response=str(data.get("response", "")),
                )
            )
        return plugins
