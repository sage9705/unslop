"""Route module that forms a circular import with services.py."""

from services import create_task


def format_error(status, message):
    return status, {"error": {"message": message}}


def handle_create_task(data):
    return create_task(data)


if __name__ == "__main__":
    print(handle_create_task({"title": "Test"}))
