import json
from typing import Iterable, Mapping, Any

from kafka import KafkaProducer

from .base import OutputStrategy


class KafkaOutputStrategy(OutputStrategy):
    def __init__(self, bootstrap_servers: str, topic: str):
        self._topic = topic
        self._producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode("utf-8"),
            acks="all",
            linger_ms=50,
        )

    def write(self, records: Iterable[Mapping[str, Any]]) -> int:
        count = 0
        for rec in records:
            self._producer.send(self._topic, rec)
            count += 1
        self._producer.flush()
        print(f"[kafka] Надіслано в топік '{self._topic}': {count}")
        return count

    def close(self) -> None:
        self._producer.close()
