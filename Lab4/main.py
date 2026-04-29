import sys

import yaml

from dataset_reader import DatasetReader
from strategies import build_strategy


CONFIG_PATH = "config.yaml"


def load_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> int:
    config = load_config(CONFIG_PATH)

    reader = DatasetReader(
        url=config["dataset"]["url"],
        limit=config["dataset"]["limit"],
        output_file=config["dataset"]["output_file"],
    )
    records = reader.fetch_and_save()

    strategy = build_strategy(config["output"])
    try:
        strategy.write(records)
    finally:
        strategy.close()

    return 0


if __name__ == "__main__":
    sys.exit(main())
