"""Business logic for tasks, independent of HTTP and SQL."""


class TaskService:
    def __init__(self):
        self._tasks = []
        self._next_id = 1

    def create_task(self, title, priority="medium"):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title is required.")
        if priority not in {"low", "medium", "high"}:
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

    def complete_task(self, task_id):
        task = next((t for t in self._tasks if t["id"] == task_id), None)
        if task is None:
            raise LookupError(f"Task {task_id} not found.")
        task["completed"] = True
        return task
