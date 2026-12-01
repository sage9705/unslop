"""Flaky test caused by millisecond timestamp collision."""

import time
import unittest


def generate_request_id():
    return f"req-{int(time.time() * 1000)}"


class TestRequestIds(unittest.TestCase):
    def test_two_requests_get_unique_ids(self):
        first = generate_request_id()
        second = generate_request_id()
        # Flaky: fails whenever both calls execute within the same millisecond!
        self.assertNotEqual(first, second)


if __name__ == "__main__":
    unittest.main()
