"""Verifying JWT algorithm, HMAC signature, and exp claim."""

import base64
import hashlib
import hmac
import json
import time


def _b64url_encode(data_bytes):
    return base64.urlsafe_b64encode(data_bytes).rstrip(b"=").decode("ascii")


def _b64url_decode(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def verify_hs256_jwt(token, secret, now=None):
    parts = token.split(".")
    if len(parts) != 3:
        return None, "Malformed token."
    header_b64, payload_b64, sig_b64 = parts
    header = json.loads(_b64url_decode(header_b64))
    if header.get("alg") != "HS256":
        return None, "Unsupported algorithm."

    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    expected_sig = hmac.new(secret.encode("utf-8"), signing_input, hashlib.sha256).digest()
    if not hmac.compare_digest(_b64url_encode(expected_sig), sig_b64):
        return None, "Invalid signature."

    payload = json.loads(_b64url_decode(payload_b64))
    current_time = int(time.time()) if now is None else now
    if payload.get("exp", 0) <= current_time:
        return None, "Token expired."
    return payload, None


if __name__ == "__main__":
    secret = "demo-secret"
    h = _b64url_encode(b'{"alg":"HS256","typ":"JWT"}')
    p = _b64url_encode(json.dumps({"sub": 1, "exp": 1000}).encode())
    sig = _b64url_encode(hmac.new(secret.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest())
    tok = f"{h}.{p}.{sig}"

    print("At t=900 (valid):", verify_hs256_jwt(tok, secret, now=900))
    print("At t=1005 (expired):", verify_hs256_jwt(tok, secret, now=1005))
