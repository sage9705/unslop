# API Documentation

*`00-foundations/09-api-development/concepts/16-api-documentation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If another developer wants to use your API tomorrow without reading your Python source code, how do they know what endpoints exist and how to call them?

---

## Why APIs Need Documentation

Your Python code is an implementation detail. An API consumer—whether a teammate, a frontend developer, or an external user—should never have to read `server.py` to figure out whether `priority` is `"high"` or `3`, or whether `POST /tasks` returns `200` or `201`.

Good API documentation provides:
- **Endpoint descriptions** (what each route does)
- **Request examples** (headers, path/query params, JSON body)
- **Response examples** (success and error payloads)
- **Status codes** (what `200`, `201`, `400`, `404` mean for that route)
- **Validation rules** (required fields, max lengths, allowed values)

---

## Machine-Readable Documentation: OpenAPI

Writing documentation in plain Markdown is helpful, but it can easily drift out of date. **OpenAPI** (formerly Swagger) is a standard YAML or JSON format for describing HTTP API contracts in a way both humans and tools can read.

Here is a minimal OpenAPI snippet describing `GET /tasks` and `POST /tasks`:

```yaml
openapi: 3.0.3
info:
  title: Task Management API
  version: 1.0.0
paths:
  /tasks:
    get:
      summary: List tasks
      parameters:
        - name: limit
          in: query
          schema:
            type: integer
            default: 20
      responses:
        "200":
          description: A paginated list of tasks
    post:
      summary: Create a task
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [title]
              properties:
                title:
                  type: string
                  minLength: 1
                  maxLength: 200
      responses:
        "201":
          description: Task created
        "400":
          description: Validation error
```

You do not need to memorize every OpenAPI keyword right now. The key takeaway is that an API's contract can be written in a structured specification that tools can render into interactive docs, validate requests against, or use to generate client code.

---

## Where This Shows Up

In `examples/08-api-documentation/openapi.yaml`, you will inspect a complete, small OpenAPI file for a Task API.

---

## Try It

Look at the OpenAPI snippet above:
1. Where does it say `title` is required?
2. What query parameter does `GET /tasks` accept, and what is its default?
3. What status codes can `POST /tasks` return?

---

## What You Need to Understand

- API consumers should not need to read server source code to use your API.
- Good documentation covers endpoints, parameters, request/response examples, status codes, and validation rules.
- OpenAPI is a standard YAML/JSON format for describing HTTP API contracts.

---

## Checkpoint

1. What five pieces of information should API reference documentation include for each endpoint?
2. Why is OpenAPI useful compared to only writing informal notes?
