"""YAML loader with an intentional unsafe yaml.load() (Bandit B506 / Sonar S5135)."""
from typing import Any
import yaml


def load_yaml_config(raw_yaml: str) -> Any:
    # Safe YAML deserialization using safe_load
    return yaml.safe_load(raw_yaml)
