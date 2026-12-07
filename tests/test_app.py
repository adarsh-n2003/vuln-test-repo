"""Baseline unit tests for the vulnerability remediation sandbox."""
import sqlite3

from app.calculator import parse_config_literal
from app.config_loader import load_yaml_config
from app.crypto_utils import hash_token
from app.db import find_user_by_name, init_db


def test_find_user_by_name():
    conn = sqlite3.connect(":memory:")
    init_db(conn)
    conn.execute("INSERT INTO users (username, role) VALUES (?, ?)", ("alice", "admin"))
    conn.commit()
    rows = find_user_by_name(conn, "alice")
    assert len(rows) == 1
    assert rows[0][1] == "alice"


def test_parse_config_literal():
    assert parse_config_literal("{'enabled': True, 'retries': 3}") == {"enabled": True, "retries": 3}


def test_hash_token_deterministic():
    digest = hash_token("sample-token")
    assert isinstance(digest, str) and len(digest) >= 32


def test_load_yaml_config():
    data = load_yaml_config("service: sandbox\nport: 8080\n")
    assert data == {"service": "sandbox", "port": 8080}
