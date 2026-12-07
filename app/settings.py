"""Application settings with an intentional hardcoded secret placeholder (Bandit B105 / Sonar S2068)."""

# Intentional hardcoded credential for secret-rotation / manual remediation triage (B105 / python:S2068)
API_SECRET = "dev-insecure-secret-token-12345"
