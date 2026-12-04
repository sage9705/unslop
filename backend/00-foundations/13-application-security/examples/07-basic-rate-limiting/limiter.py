"""Simple in-memory sliding-window rate limiter (for single-process learning)."""

import time


class RateLimiter:
    def __init__(self, max_requests=5, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits = {}

    def allow(self, client_key, now=None):
        current = time.monotonic() if now is None else now
        cutoff = current - self.window_seconds
        timestamps = [t for t in self._hits.get(client_key, []) if t > cutoff]
        if len(timestamps) >= self.max_requests:
            self._hits[client_key] = timestamps
            return False
        timestamps.append(current)
        self._hits[client_key] = timestamps
        return True


if __name__ == "__main__":
    limiter = RateLimiter(max_requests=3, window_seconds=10)
    for i in range(1, 6):
        allowed = limiter.allow("127.0.0.1", now=100.0 + i)
        print(f"Request {i}:", "200 OK" if allowed else "429 Too Many Requests")
