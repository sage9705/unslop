"""Separating server-side diagnostic logging from client-facing error messages."""

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)
logger = logging.getLogger("task_api")


def handle_create_task(request_id, project_id):
    try:
        raise OSError("Simulated disk write failure")
    except OSError:
        logger.exception("Operation=create_task request_id=%s project_id=%s failed", request_id, project_id)
        return 500, {
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "Something went wrong while processing your request.",
            }
        }


if __name__ == "__main__":
    status, response = handle_create_task(request_id="req-abc123", project_id=8)
    print("Client receives:", status, response)
