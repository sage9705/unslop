"""API tests verifying HTTP status codes, headers, and JSON bodies."""

import json
import threading
import unittest
import urllib.error
import urllib.request

from server import start_test_server


class TestTasksApi(unittest.TestCase):
    def setUp(self):
        self.server = start_test_server()
        self.port = self.server.server_port
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def _request(self, method, path, body=None):
        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = urllib.request.Request(
            f"http://localhost:{self.port}{path}",
            data=data,
            method=method,
            headers={"Content-Type": "application/json"} if data else {},
        )
        try:
            with urllib.request.urlopen(req) as resp:
                return resp.status, resp.headers.get("Content-Type"), json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            return exc.code, exc.headers.get("Content-Type"), json.loads(exc.read().decode("utf-8"))

    def test_post_and_get_tasks(self):
        status, ctype, created = self._request("POST", "/tasks", {"title": "Test API"})
        self.assertEqual(status, 201)
        self.assertEqual(ctype, "application/json")
        self.assertEqual(created["title"], "Test API")

        status, _, listed = self._request("GET", "/tasks")
        self.assertEqual(status, 200)
        self.assertEqual(len(listed["items"]), 1)

    def test_post_empty_title_returns_400(self):
        status, _, body = self._request("POST", "/tasks", {"title": "   "})
        self.assertEqual(status, 400)
        self.assertEqual(body["error"]["code"], "VALIDATION_ERROR")


if __name__ == "__main__":
    unittest.main()
