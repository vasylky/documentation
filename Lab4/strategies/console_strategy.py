import json
from typing import Iterable, Mapping, Any

from .base import OutputStrategy


class ConsoleOutputStrategy(OutputStrategy):
    def __init__(self, pretty: bool = True):
        self._indent = 2 if pretty else None

    def write(self, records: Iterable[Mapping[str, Any]]) -> int:
        count = 0
        for rec in records:
            print(json.dumps(rec, ensure_ascii=False, indent=self._indent))
            print("-" * 60)
            count += 1
        print(f"[console] Виведено записів: {count}")
        return count
