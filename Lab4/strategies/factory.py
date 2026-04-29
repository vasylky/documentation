from typing import Mapping, Any

from .base import OutputStrategy
from .console_strategy import ConsoleOutputStrategy
from .kafka_strategy import KafkaOutputStrategy
from .redis_strategy import RedisOutputStrategy


def build_strategy(output_cfg: Mapping[str, Any]) -> OutputStrategy:
    """Створити стратегію за конфігом. Це єдине місце де згадуються конкретні класи."""
    name = output_cfg.get("strategy", "console").lower()

    if name == "console":
        cfg = output_cfg.get("console", {}) or {}
        return ConsoleOutputStrategy(pretty=cfg.get("pretty", True))

    if name == "kafka":
        cfg = output_cfg["kafka"]
        return KafkaOutputStrategy(
            bootstrap_servers=cfg["bootstrap_servers"],
            topic=cfg["topic"],
        )

    if name == "redis":
        cfg = output_cfg["redis"]
        return RedisOutputStrategy(
            host=cfg["host"],
            port=cfg["port"],
            db=cfg["db"],
            key_prefix=cfg["key_prefix"],
        )

    raise ValueError(f"Невідома стратегія виводу: {name}")
