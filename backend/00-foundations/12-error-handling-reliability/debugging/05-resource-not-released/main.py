"""Broken resource handling that leaks an open file handle on error."""

import json
import os
import tempfile

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmpdir:
        path = os.path.join(tmpdir, "bad.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write("{bad json")

        leaked = open(path, "r", encoding="utf-8")
        try:
            json.loads(leaked.read())
            leaked.close()
        except json.JSONDecodeError:
            print("Closed after error?", leaked.closed)
            leaked.close()
