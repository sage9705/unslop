"""Loading secrets from environment variables instead of source code."""

import os


def load_settings(env=None):
    source = os.environ if env is None else env
    secret = source.get("TASK_API_SECRET", "").strip()
    if not secret:
        raise RuntimeError("Missing required environment variable: TASK_API_SECRET")
    return {
        "db_path": source.get("TASK_DB_PATH", "tasks.db"),
        "api_secret": secret,
    }


if __name__ == "__main__":
    try:
        load_settings({})
    except RuntimeError as exc:
        print("Failed fast on missing secret:", exc)

    settings = load_settings({"TASK_API_SECRET": "dev-only-secret-value"})
    print("Loaded db_path:", settings["db_path"], "| secret length:", len(settings["api_secret"]))
