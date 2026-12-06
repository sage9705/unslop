"""Login verification with status check and non-enumerating 401 responses."""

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


USERS = {
    "ada@example.com": {"id": 1, "email": "ada@example.com", "password_hash": hash_password("ada-pass-123"), "status": "active"},
    "locked@example.com": {"id": 2, "email": "locked@example.com", "password_hash": hash_password("locked-pass-123"), "status": "suspended"},
}


def authenticate(email, password):
    user = USERS.get((email or "").strip().lower())
    if user is None or not verify_password(password or "", user["password_hash"]):
        return 401, {"error": {"code": "INVALID_CREDENTIALS", "message": "Invalid email or password."}}
    if user["status"] != "active":
        return 403, {"error": {"code": "ACCOUNT_INACTIVE", "message": "Account is not active."}}
    return 200, {"id": user["id"], "email": user["email"]}


if __name__ == "__main__":
    print("Valid:", authenticate("ada@example.com", "ada-pass-123"))
    print("Wrong password:", authenticate("ada@example.com", "wrong"))
    print("Unknown email:", authenticate("nobody@example.com", "wrong"))
    print("Suspended:", authenticate("locked@example.com", "locked-pass-123"))
