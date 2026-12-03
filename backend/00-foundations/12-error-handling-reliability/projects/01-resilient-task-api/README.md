# Project: Resilient Task API

*`00-foundations/12-error-handling-reliability/projects/01-resilient-task-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

Upgrade your Task Management API so that it behaves predictably under failure—validating inputs, rolling back failed transactions, cleaning up resources, logging diagnostics, and retrying safe external calls with timeouts.

```
                 TASK MANAGEMENT API
                          |
                 +--------+--------+
                 |                 |
                 v                 v
            HTTP REQUEST       DATABASE
                 |                 |
                 v                 v
            VALIDATION        SQL OPERATIONS
                 |                 |
                 v                 v
           BUSINESS LOGIC     TRANSACTIONS
                 |                 |
                 +--------+--------+
                          |
                          v
                    ERROR HANDLING
                          |
                 +--------+--------+
                 |                 |
                 v                 v
            CLIENT RESPONSE    APPLICATION LOG
```

---

## Key Scenarios to Handle

1. **Invalid task:** Empty `title` or invalid `priority` → `400 VALIDATION_ERROR` with field `details`.
2. **Missing task or project:** Non-existent ID → `404 NOT_FOUND`.
3. **Database failure mid-operation:** Multi-step write fails halfway → transaction rolls back cleanly; no partial state saved.
4. **Simulated external service unavailable:** Bounded retry (e.g., max 3 attempts with timeout) for idempotent/keyed operations, and graceful fallback or controlled `503` if exhausted.

See [`requirements/README.md`](./requirements/README.md) for the full requirements checklist.
