# API Design: Task Management API

*`00-foundations/09-api-development/projects/01-task-management-api/api-design/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Contract Overview

The full machine-readable contract lives in [`openapi.yaml`](./openapi.yaml). Below are key payload examples to guide your implementation.

### Create User (`POST /users`)

Request:
```json
{
  "name": "Ada Lovelace",
  "email": "ada@example.com"
}
```

Response (`201 Created`):
```json
{
  "id": 1,
  "name": "Ada Lovelace",
  "email": "ada@example.com",
  "created_at": "2026-12-01T10:30:00Z"
}
```

### Create Project (`POST /projects`)

Request:
```json
{
  "owner_id": 1,
  "name": "Website Redesign",
  "description": "Refresh landing page and docs"
}
```

Response (`201 Created`):
```json
{
  "id": 1,
  "owner_id": 1,
  "name": "Website Redesign",
  "description": "Refresh landing page and docs",
  "created_at": "2026-12-01T10:32:00Z"
}
```

### List Project Tasks (`GET /projects/1/tasks?completed=false&limit=20&offset=0`)

Response (`200 OK`):
```json
{
  "items": [
    {
      "id": 1,
      "project_id": 1,
      "assignee_id": 1,
      "title": "Build API",
      "completed": false,
      "priority": "high",
      "created_at": "2026-12-01T10:35:00Z"
    }
  ],
  "pagination": {
    "limit": 20,
    "offset": 0,
    "total": 1,
    "has_next": false
  }
}
```
