# Tool Guide: Test Discovery

*`00-foundations/11-testing/tools/03-test-discovery.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## How Python Discovers Tests

When your tests live in a `tests/` directory (with `unit/`, `integration/`, `api/` subfolders), use `discover`:

```bash
python -m unittest discover -s tests -v
```

- `-s tests`: start searching inside the `tests/` directory.
- Default pattern: files matching `test*.py` (e.g., `test_tasks.py`).
- If subfolders are packages, include an empty `__init__.py` in `tests/` and its subfolders so imports work cleanly from the project root.

---

## Common Discovery Pitfall

If you name a file `tasks_test.py` instead of `test_tasks.py`, `unittest discover` will skip it unless you pass `-p "*_test.py"`. Stick to `test_*.py` everywhere.
