"""Bounded retry loop for transient failures."""

import time


class TransientError(Exception):
    pass


def fetch_with_retry(operation, max_attempts=3, delay_seconds=0.1):
    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except TransientError as exc:
            print(f"Attempt {attempt}/{max_attempts} failed: {exc}")
            if attempt == max_attempts:
                raise
            time.sleep(delay_seconds * attempt)


if __name__ == "__main__":
    attempts = {"count": 0}

    def flaky_external_call():
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise TransientError("503 Service Unavailable")
        return {"status": "ok", "data": [1, 2, 3]}

    result = fetch_with_retry(flaky_external_call)
    print("Succeeded:", result)
