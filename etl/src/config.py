from pathlib import Path

import yaml


def load_config(config_path: str | None = None) -> dict:
    path = Path(config_path or Path(__file__).resolve().parent.parent / "config.yml")

    with path.open("r", encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)
