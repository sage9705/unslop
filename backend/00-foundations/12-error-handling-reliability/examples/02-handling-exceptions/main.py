"""Catching specific exceptions deliberately."""

import json


def load_port_from_config(path, default_port=8000):
    try:
        with open(path, "r", encoding="utf-8") as f:
            config = json.load(f)
        port = int(config["port"])
    except FileNotFoundError:
        print(f"Config '{path}' not found; using default port {default_port}.")
        return default_port
    except json.JSONDecodeError as exc:
        raise ValueError(f"Config '{path}' contains invalid JSON: {exc}") from exc
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"Config '{path}' has invalid 'port': {exc}") from exc
    else:
        return port


if __name__ == "__main__":
    print("Port:", load_port_from_config("nonexistent_config.json"))
