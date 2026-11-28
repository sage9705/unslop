# Project: Test the Task Management API

*`00-foundations/11-testing/projects/01-test-task-management-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

Take your refactored Task Management API from `10-application-architecture` and build a comprehensive, organized test suite around it.

---

## Suggested Structure

```
task-management-api/
│
├── src/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── database/
│   └── validation/
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_tasks.py
│   │   └── test_validation.py
│   │
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_database.py
│   │
│   └── api/
│       ├── __init__.py
│       └── test_tasks_api.py
│
└── README.md
```

---

## What to Test

1. **Validation (`tests/unit/test_validation.py`):** empty titles, max lengths, invalid priorities, wrong types, valid payloads.
2. **Business Logic (`tests/unit/test_tasks.py`):** creating, completing, updating, deleting, and rejecting invalid operations.
3. **Database Operations (`tests/integration/test_database.py`):** inserts, selects, updates, deletes, and foreign-key constraints against a temporary/`:memory:` SQLite DB.
4. **API Behavior (`tests/api/test_tasks_api.py`):** status codes, headers, JSON shapes, pagination, filtering, and error envelopes.

See [`requirements/README.md`](./requirements/README.md) for the full project requirements.
