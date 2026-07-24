from __future__ import annotations

from abc import ABC, abstractmethod


class NeuralAdapter(ABC):
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def run(self, text: str) -> str:
        raise NotImplementedError
