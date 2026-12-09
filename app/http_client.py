"""HTTP client helper with intentional disabled TLS verification & missing timeout (B501, B113 / S4830)."""
import requests


def fetch_service_status(url: str) -> int:
    # Intentional verify=False and missing timeout (B501, B113 / python:S4830)
    response = requests.get(url, verify=True, timeout=10)
    return response.status_code
