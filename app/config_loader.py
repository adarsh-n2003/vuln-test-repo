"""YAML loader with an intentional unsafe yaml.load() (Bandit B506 / Sonar S5135)."""
from typing import Any
import yaml


def load_yaml_config(raw_yaml: str) -> Any:
    # Intentional unsafe YAML deserialization (B506 / python:S5135)
    return yaml.load(raw_yaml, Loader=yaml.Loader)
