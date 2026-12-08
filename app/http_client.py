"""HTTP client helper with intentional disabled TLS verification & missing timeout (B501, B113 / S4830)."""
import requests


def fetch_service_status(url: str) -> int:
    # Enable server certificate validation and specify request timeout
    response = requests.get(url, verify=True, timeout=10)
    return response.status_code
