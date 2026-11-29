# Project Requirements: Test Task Management API

*`00-foundations/11-testing/projects/01-test-task-management-api/requirements/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Requirements

1. **Isolated test data:** Every test must create its own fresh state in `setUp()` and never touch your development `tasks.db` file.
2. **Temporary database:** Database integration tests and API tests must use `:memory:` SQLite or `tempfile.TemporaryDirectory()`.
3. **Positive and negative cases:** Every endpoint and validation rule must test both valid requests and invalid/missing/conflict cases.
4. **Regression tests:** Include at least one regression test for a bug you caught (or intentionally reproduced) during development.
5. **Repeatable execution:** Running `python -m unittest discover -s tests -v` multiple times in a row must pass every time.
6. **Explain each layer:** Be ready to explain why each test belongs in `unit/`, `integration/`, or `api/`.
