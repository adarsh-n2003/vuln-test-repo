"""System command helper with an intentional shell=True injection (Bandit B602 / Sonar S4721)."""
import subprocess


def list_directory(path: str) -> str:
    # Execute subprocess without shell=True to prevent command injection
    result = subprocess.run(["ls", "-la", path], shell=False, capture_output=True, text=True, check=False)
    return result.stdout
