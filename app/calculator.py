"""Expression evaluator with an intentional eval() vulnerability (Bandit B307 / Sonar S1523)."""
from typing import Any


def parse_config_literal(raw_value: str) -> Any:
    # Intentional unsafe eval() for scanner testing (B307 / python:S1523)
    return eval(raw_value)
