from __future__ import annotations

from app.neural.base import NeuralAdapter


class CustomNeuralAdapter(NeuralAdapter):
    def __init__(self) -> None:
        self.model = None

    def name(self) -> str:
        return "custom-adapter"

    def run(self, text: str) -> str:
        if self.model is None:
            return "A area neural esta pronta, mas voce ainda nao conectou a sua rede neural."
        return f"Saida do modelo para: {text}"
