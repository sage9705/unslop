"""Salted password hashing and constant-time verification using stdlib scrypt."""

import hashlib
import hmac
import secrets


def hash_password(password):
    salt = secrets.token_bytes(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${derived.hex()}"


def verify_password(password, stored_hash):
    salt_hex, expected_hex = stored_hash.split("$", 1)
    salt = bytes.fromhex(salt_hex)
    expected = bytes.fromhex(expected_hex)
    actual = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return hmac.compare_digest(actual, expected)


if __name__ == "__main__":
    h1 = hash_password("correct-horse-battery-staple")
    h2 = hash_password("correct-horse-battery-staple")
    print("Same password, different salted hashes:")
    print(" ", h1[:40] + "...")
    print(" ", h2[:40] + "...")
    print("Verify right password:", verify_password("correct-horse-battery-staple", h1))
    print("Verify wrong password:", verify_password("wrong-password", h1))
