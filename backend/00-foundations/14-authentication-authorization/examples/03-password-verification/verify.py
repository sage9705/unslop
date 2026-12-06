"""Constant-time password verification against a stored scrypt hash."""

import hashlib
import hmac
import secrets


def hash_password(password):
    salt = secrets.token_bytes(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${derived.hex()}"


def verify_password(password, stored_hash):
    salt_hex, expected_hex = stored_hash.split("$", 1)
    actual = hashlib.scrypt(password.encode("utf-8"), salt=bytes.fromhex(salt_hex), n=2**14, r=8, p=1)
    return hmac.compare_digest(actual, bytes.fromhex(expected_hex))


if __name__ == "__main__":
    stored = hash_password("hunter2-is-bad")
    print("Right password:", verify_password("hunter2-is-bad", stored))
    print("Wrong password:", verify_password("wrong-guess", stored))
