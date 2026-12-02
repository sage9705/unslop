"""Guaranteed cleanup using context managers even when exceptions occur."""

import json
import os
import tempfile


def read_json_safely(path):
    with open(path, "r", encoding="utf-8") as handle:
        print("File opened; closed =", handle.closed)
        return json.loads(handle.read())


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "bad.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write("{invalid json")
        try:
            read_json_safely(path)
        except json.JSONDecodeError:
            print("Caught JSONDecodeError; temporary directory will still be cleaned up.")
