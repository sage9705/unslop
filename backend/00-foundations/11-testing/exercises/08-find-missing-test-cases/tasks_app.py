"""Small task module with partially tested behavior."""

ALLOWED_PRIORITIES = {"low", "medium", "high"}


class TaskManager:
    def __init__(self):
        self._tasks = []
        self._next_id = 1

    def create_task(self, title, priority="medium"):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title is required.")
        if len(title.strip()) > 100:
            raise ValueError("Title too long.")
        if priority not in ALLOWED_PRIORITIES:
            raise ValueError("Invalid priority.")
        task = {
            "id": self._next_id,
            "title": title.strip(),
            "priority": priority,
            "completed": False,
        }
        self._next_id += 1
        self._tasks.append(task)
        return task

    def filter_tasks(self, completed=None, priority=None):
        results = self._tasks
        if completed is not None:
            results = [t for t in results if t["completed"] == completed]
        if priority is not None:
            results = [t for t in results if t["priority"] == priority]
        return results

    def delete_task(self, task_id):
        for i, task in enumerate(self._tasks):
            if task["id"] == task_id:
                return self._tasks.pop(i)
        raise LookupError(f"Task {task_id} not found.")
