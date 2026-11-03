# What Is an API?

*`00-foundations/09-api-development/concepts/01-what-is-an-api.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How can another program use functionality that my application provides without needing to know how that application is implemented internally?

---

## API as an Interface

An **API** (Application Programming Interface) is a defined boundary between your application and the outside world.

Think of a mobile banking app checking your account balance. The mobile app does not connect to the bank's database, run SQL queries, or read internal server files. Instead, it sends a request to an API endpoint:

```
GET /accounts/42
```

The server receives the request, runs its internal logic, queries the database, and sends back a structured response:

```json
{
  "id": 42,
  "owner": "Ada Lovelace",
  "balance": 1250.00,
  "currency": "USD"
}
```

The mobile app only needs to know **what to ask for** and **what shape the response will have**. It does not know whether the server uses Python, SQLite, PostgreSQL, or flat files.

---

## Client, Server, and API Consumers

In an HTTP API:

- **Server (API Provider):** The application that owns the data and business rules, listens for requests, and returns responses.
- **Client (API Consumer):** Any program that calls the API. A consumer might be:
  - a web browser running JavaScript,
  - a mobile app on iOS or Android,
  - a command-line script using `curl` or Python,
  - another backend service.

Because the API is a stable interface, you can change how the server stores data internally without breaking any of those consumers—as long as the API's requests and responses stay the same.

---

## Exposing Functionality

An API does not expose everything your application does internally. It exposes only the operations and data that clients are meant to use:

- Creating a task
- Listing tasks
- Updating a task's status
- Deleting a task

Internal details—such as database table names, SQL queries, helper functions, or password hashes—stay hidden behind the interface.

---

## Request and Response

Every interaction with an HTTP API follows the request-response cycle:

1. The **client** sends an HTTP request (method, URL, headers, optional body).
2. The **API** validates the request, runs application logic, and interacts with storage.
3. The **server** sends an HTTP response (status code, headers, optional JSON body).

---

## Where This Shows Up

In `06-first-server`, you built a personal task API. Whether you test it with `curl` from the terminal or connect a web frontend to it later, both are API consumers using the exact same HTTP interface.

---

## Try It

Think about a weather app on your phone:

1. What is the client?
2. What is the server?
3. What information does the client need to send in a request?
4. What information does the server need to return?
5. Why shouldn't the phone app connect directly to the weather service's database?

---

## What You Need to Understand

- An API is the contract/interface through which other programs use your application.
- Clients (browsers, mobile apps, scripts, other services) are API consumers.
- The API hides internal implementation details like database schemas and internal functions.
- Communication happens through structured requests and responses.

---

## Checkpoint

Explain, in your own words:

1. Why do applications expose an API instead of letting clients access the database directly?
2. Name three different kinds of API consumers.
3. What is the difference between an application's internal implementation and its API?
