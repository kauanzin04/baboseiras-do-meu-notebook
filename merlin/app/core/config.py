from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(r"C:\COISAS COISADAS DO VSCODE\merlin")
CONFIG_DIR = BASE_DIR / "config"
CONFIG_PATH = CONFIG_DIR / "settings.json"


@dataclass(slots=True)
class MerlinConfig:
    base_dir: Path
    data_dir: Path
    plugins_dir: Path
    browser_command: str
    browser_name: str
    voice_wake_word: str
    locale: str


def load_config() -> MerlinConfig:
    default = {
        "browser_command": "start opera",
        "browser_name": "Opera",
        "voice_wake_word": "merlin",
        "locale": "pt-BR",
        "paths": {
            "data_dir": "data",
            "plugins_dir": "plugins",
        },
    }

    if CONFIG_PATH.exists():
        try:
            loaded = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except Exception:
            loaded = {}
    else:
        loaded = {}

    merged = {**default, **loaded}
    merged_paths = {**default["paths"], **loaded.get("paths", {})}

    config = MerlinConfig(
        base_dir=BASE_DIR,
        data_dir=BASE_DIR / merged_paths["data_dir"],
        plugins_dir=BASE_DIR / merged_paths["plugins_dir"],
        browser_command=str(merged["browser_command"]),
        browser_name=str(merged["browser_name"]),
        voice_wake_word=str(merged["voice_wake_word"]),
        locale=str(merged["locale"]),
    )

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    if not CONFIG_PATH.exists():
        CONFIG_PATH.write_text(
            json.dumps(
                {
                    "browser_command": config.browser_command,
                    "browser_name": config.browser_name,
                    "voice_wake_word": config.voice_wake_word,
                    "locale": config.locale,
                    "paths": merged_paths,
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
    return config
