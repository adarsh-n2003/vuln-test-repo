"""Expression evaluator using ast.literal_eval for safe evaluation."""
import ast
from typing import Any


def parse_config_literal(raw_value: str) -> Any:
    # Safe evaluation of literal structures
    return ast.literal_eval(raw_value)
