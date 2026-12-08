"""Hashing helper with an intentional weak MD5 hash (Bandit B324 / Sonar S4790)."""
import hashlib


def hash_token(token: str) -> str:
    # Use secure SHA-256 algorithm instead of weak MD5
    return hashlib.sha256(token.encode("utf-8")).hexdigest()
