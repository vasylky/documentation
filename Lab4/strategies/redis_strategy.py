import json
from typing import Iterable, Mapping, Any

import redis

from .base import OutputStrategy


class RedisOutputStrategy(OutputStrategy):
    def __init__(self, host: str, port: int, db: int, key_prefix: str):
        self._client = redis.Redis(host=host, port=port, db=db, decode_responses=True)
        self._key_prefix = key_prefix

    def write(self, records: Iterable[Mapping[str, Any]]) -> int:
        count = 0
        pipe = self._client.pipeline()
        for rec in records:
            key = f"{self._key_prefix}{count}"
            pipe.set(key, json.dumps(rec, ensure_ascii=False))
            count += 1
        pipe.execute()
        print(f"[redis] Записано ключів з префіксом '{self._key_prefix}': {count}")
        return count

    def close(self) -> None:
        self._client.close()
