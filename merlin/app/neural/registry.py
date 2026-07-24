from __future__ import annotations

from app.neural.custom_adapter import CustomNeuralAdapter


class NeuralRegistry:
    def __init__(self, config) -> None:
        self.config = config
        self.adapter = CustomNeuralAdapter()

    def status(self) -> str:
        return f"Modulo neural carregado: {self.adapter.name()}"

    def run(self, text: str) -> str:
        return self.adapter.run(text)
