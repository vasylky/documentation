import json
import os
from typing import List, Dict, Any

import requests


class DatasetReader:
    """Завантажує датасет з SODA API та зберігає у JSON-файл.
    Окремий від коду виводу — згідно з вимогою лабораторної."""

    def __init__(self, url: str, limit: int, output_file: str):
        self._url = url
        self._limit = limit
        self._output_file = output_file

    def fetch_and_save(self) -> List[Dict[str, Any]]:
        print(f"[reader] Завантажую {self._limit} записів з {self._url}")
        response = requests.get(self._url, params={"$limit": self._limit}, timeout=30)
        response.raise_for_status()
        data = response.json()

        os.makedirs(os.path.dirname(self._output_file), exist_ok=True)
        with open(self._output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"[reader] Збережено {len(data)} записів у {self._output_file}")
        return data

    def load_from_file(self) -> List[Dict[str, Any]]:
        with open(self._output_file, "r", encoding="utf-8") as f:
            return json.load(f)
