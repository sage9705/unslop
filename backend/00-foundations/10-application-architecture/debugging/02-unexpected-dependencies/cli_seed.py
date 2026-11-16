"""CLI script trying to reuse business logic from services.py."""

from services import create_task

if __name__ == "__main__":
    task = create_task("Seeded from CLI", http_handler=None)
    print("Created:", task)
