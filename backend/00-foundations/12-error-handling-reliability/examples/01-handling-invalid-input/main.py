"""Boundary validation raising a structured ValidationError."""


class ValidationError(Exception):
    def __init__(self, details):
        super().__init__("Validation failed")
        self.details = details


def create_task(payload):
    if not isinstance(payload, dict):
        raise ValidationError({"_body": "Must be a dictionary."})
    errors = {}
    title = payload.get("title")
    if not isinstance(title, str) or not title.strip():
        errors["title"] = "Title is required."
    priority = payload.get("priority", "medium")
    if priority not in {"low", "medium", "high"}:
        errors["priority"] = "Priority must be low, medium, or high."
    if errors:
        raise ValidationError(errors)
    return {"title": title.strip(), "priority": priority, "completed": False}


if __name__ == "__main__":
    for sample in [{"title": "Learn error handling", "priority": "high"}, {"title": "", "priority": "mega"}]:
        try:
            print("Created:", create_task(sample))
        except ValidationError as exc:
            print("Rejected:", exc.details)
