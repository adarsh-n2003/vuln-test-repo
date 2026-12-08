"""Expression evaluator with an intentional eval() vulnerability (Bandit B307 / Sonar S1523)."""
import ast
from typing import Any


def parse_config_literal(raw_value: str) -> Any:
    # Safe evaluation of literal structure using ast.literal_eval
    return ast.literal_eval(raw_value)
