"""Broken script that swallows exceptions and falsely reports success."""

import json


def save_tasks(path, tasks):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(tasks, f)
    except Exception:
        # Bug: silently swallows PermissionError / FileNotFoundError!
        pass


if __name__ == "__main__":
    save_tasks("/nonexistent_dir_xyz/tasks.json", [{"id": 1, "title": "Important"}])
    print("Saved!")
