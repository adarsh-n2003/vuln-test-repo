"""Hashing helper with an intentional weak MD5 hash (Bandit B324 / Sonar S4790)."""
import hashlib


def hash_token(token: str) -> str:
    # Intentional weak hash algorithm for scanner testing (B324 / python:S4790)
    return hashlib.sha256(token.encode("utf-8")).hexdigest()
