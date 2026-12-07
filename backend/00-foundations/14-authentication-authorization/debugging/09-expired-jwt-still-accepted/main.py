"""Broken JWT verification that checks signature but ignores exp claim."""

import base64
import hashlib
import hmac
import json
import time


def _b64url_encode(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _b64url_decode(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def verify_jwt(token, secret):
    h, p, sig = token.split(".")
    expected = _b64url_encode(hmac.new(secret.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest())
    if not hmac.compare_digest(expected, sig):
        return None, "Invalid signature"
    payload = json.loads(_b64url_decode(p))
    # Bug: never checks payload["exp"] against current time!
    return payload, None


if __name__ == "__main__":
    secret = "demo-secret"
    h = _b64url_encode(b'{"alg":"HS256","typ":"JWT"}')
    p = _b64url_encode(json.dumps({"sub": 1, "exp": int(time.time()) - 3600}).encode())  # Expired 1 hour ago!
    s = _b64url_encode(hmac.new(secret.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest())
    print("Expired JWT result (should be rejected!):", verify_jwt(f"{h}.{p}.{s}", secret))
