import hashlib
import hmac
import os
from database import get_connection

def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16).hex()
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt), 200_000
    ).hex()
    return password_hash, salt

def create_user(username, password):
    password_hash, salt = hash_password(password)
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)",
                (username, password_hash, salt)
            )
            conn.commit()
        return True
    except Exception:
        return False

def verify_user(username, password):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT password_hash, salt FROM users WHERE username = ?", (username,)
        ).fetchone()
    if row is None:
        return False
    stored_hash, salt = row
    entered_hash, _ = hash_password(password, salt)
    return hmac.compare_digest(stored_hash, entered_hash)
