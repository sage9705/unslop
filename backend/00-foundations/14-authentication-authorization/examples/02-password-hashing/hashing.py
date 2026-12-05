"""Salted scrypt password hashing demonstration."""

import hashlib
import secrets


def hash_password(password):
    salt = secrets.token_bytes(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${derived.hex()}"


if __name__ == "__main__":
    print("Hash 1:", hash_password("my-secret-password"))
    print("Hash 2:", hash_password("my-secret-password"))
