"""Broken login failing due to unnormalized email and re-salted verification."""

import hashlib
import hmac
import secrets

USERS = {}


def hash_password(password):
    salt = secrets.token_bytes(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${derived.hex()}"


def register(email, password):
    # Bug 1: stores unnormalized email
    USERS[email] = hash_password(password)


def verify_password(password, stored_hash):
    # Bug 2: generates a fresh random salt instead of using the salt inside stored_hash!
    _, expected_hex = stored_hash.split("$", 1)
    wrong_salt = secrets.token_bytes(16)
    actual = hashlib.scrypt(password.encode("utf-8"), salt=wrong_salt, n=2**14, r=8, p=1)
    return hmac.compare_digest(actual, bytes.fromhex(expected_hex))


def login(email, password):
    stored = USERS.get(email.strip().lower())
    return stored is not None and verify_password(password, stored)


if __name__ == "__main__":
    register("Ada@Example.com", "correct-password-123")
    print("Login result (should be True!):", login("ada@example.com", "correct-password-123"))
