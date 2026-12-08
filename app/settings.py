"""Application settings with an intentional hardcoded secret placeholder (Bandit B105 / Sonar S2068)."""
import os

# Load API_SECRET from environment variable to prevent hardcoded credentials (S2068)
API_SECRET = os.getenv("API_SECRET", "")
