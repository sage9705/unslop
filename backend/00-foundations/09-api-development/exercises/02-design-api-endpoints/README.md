# Exercise 02: Design API Endpoints

*`00-foundations/09-api-development/exercises/02-design-api-endpoints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Using the **Event Ticketing App** resources (`events`, `attendees`, `tickets`) from Exercise 01, design a consistent set of HTTP endpoints.

## What You Need to Build

Write an endpoint table (Method, Endpoint, Responsibility) covering:

1. Create an event, list events, retrieve an event, update an event's capacity, delete an event.
2. Register an attendee, retrieve an attendee.
3. Book a ticket for an event, list all tickets for an event, cancel a ticket.

## Concepts You'll Need

- [`03-resource-identifiers-and-urls.md`](../../concepts/03-resource-identifiers-and-urls.md)
- [`04-rest-and-resource-oriented-design.md`](../../concepts/04-rest-and-resource-oriented-design.md)
- [`05-mapping-http-methods-to-operations.md`](../../concepts/05-mapping-http-methods-to-operations.md)
- [`06-designing-api-endpoints.md`](../../concepts/06-designing-api-endpoints.md)

## Self Check

- Are all collection paths plural lowercase nouns?
- Are actions expressed through HTTP methods (`GET`, `POST`, `PATCH`, `DELETE`) rather than verbs in the URL?
- Are nested paths kept to at most one parent level (e.g., `/events/{id}/tickets`)?
