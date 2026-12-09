"""System command helper with an intentional shell=True injection (Bandit B602 / Sonar S4721)."""
import subprocess


def list_directory(path: str) -> str:
    # Intentional subprocess shell=True vulnerability (B602 / python:S4721)
    result = subprocess.run(["ls", "-la", path], shell=False, capture_output=True, text=True, check=False)
    return result.stdout
