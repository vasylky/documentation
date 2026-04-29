from abc import ABC, abstractmethod
from typing import Iterable, Mapping, Any


class OutputStrategy(ABC):
    """Абстрактна стратегія виводу даних (GoF Strategy)."""

    @abstractmethod
    def write(self, records: Iterable[Mapping[str, Any]]) -> int:
        """Записати записи у цільове сховище. Повертає кількість записів."""

    def close(self) -> None:
        """Звільнити ресурси (за потреби)."""
