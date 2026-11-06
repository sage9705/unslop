# Example 08: API Documentation

*`00-foundations/09-api-development/examples/08-api-documentation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Provides an introductory OpenAPI 3.0.3 specification (`openapi.yaml`) documenting the Task API's endpoints, query parameters, request schemas, response schemas, and error responses.

## Concepts It Demonstrates

- [`15-api-contracts.md`](../../concepts/15-api-contracts.md)
- [`16-api-documentation.md`](../../concepts/16-api-documentation.md)

## How to Read `openapi.yaml`

Open [`openapi.yaml`](./openapi.yaml) and notice the four main sections:

1. `info`: API title and version.
2. `paths`: Every endpoint (`/tasks`, `/tasks/{id}`) and HTTP method (`get`, `post`, `patch`, `delete`).
3. `responses`: Every expected status code (`200`, `201`, `204`, `400`, `404`) and its schema.
4. `components.schemas`: Reusable data models (`Task`, `CreateTaskRequest`, `ErrorResponse`).

## Try Changing

- Add a `DELETE /tasks/{id}` operation returning `204` and `404`.
- Add a `priority` query parameter to `GET /tasks` with `enum: [low, medium, high]`.
