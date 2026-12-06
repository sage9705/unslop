"""Inspecting JWT structure (Header.Payload.Signature) using stdlib."""

import base64
import hashlib
import hmac
import json


def _b64url_encode(data_bytes):
    return base64.urlsafe_b64encode(data_bytes).rstrip(b"=").decode("ascii")


def _b64url_decode(text):
    padded = text + "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(padded.encode("ascii"))


def make_hs256_jwt(payload, secret):
    header_b64 = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}).encode("utf-8"))
    payload_b64 = _b64url_encode(json.dumps(payload).encode("utf-8"))
    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    sig = hmac.new(secret.encode("utf-8"), signing_input, hashlib.sha256).digest()
    return f"{header_b64}.{payload_b64}.{_b64url_encode(sig)}"


if __name__ == "__main__":
    token = make_hs256_jwt({"sub": 42, "role": "member", "exp": 1800000000}, "demo-secret")
    h, p, s = token.split(".")
    print("JWT:", token)
    print("Decoded header (no secret needed!):", json.loads(_b64url_decode(h)))
    print("Decoded payload (no secret needed!):", json.loads(_b64url_decode(p)))
