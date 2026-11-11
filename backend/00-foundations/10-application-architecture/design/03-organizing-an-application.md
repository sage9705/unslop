# Design Task 03: Organizing an Application

*`00-foundations/10-application-architecture/design/03-organizing-an-application.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Compare two ways to organize a medium-sized Python API:

**Option A (by technical role):**
```
src/
├── routes/ (users.py, projects.py, tasks.py)
├── services/ (users.py, projects.py, tasks.py)
└── db/ (users.py, projects.py, tasks.py)
```

**Option B (by feature/resource):**
```
src/
├── users/ (routes.py, service.py, db.py)
├── projects/ (routes.py, service.py, db.py)
└── tasks/ (routes.py, service.py, db.py)
```

---

## Your Task

1. For a 3-resource Task Management API, write down:
   - One advantage of Option A (grouping by layer).
   - One advantage of Option B (grouping by resource).
2. Decide which structure feels clearer for your current project size—or whether a flat `src/` (`routes.py`, `services.py`, `data_access.py`) is even better right now.
3. Explain why **clear responsibilities** matter more than which of these two folder trees you pick.

---

## Next Step

Move to [`04-tracing-dependencies.md`](./04-tracing-dependencies.md).
