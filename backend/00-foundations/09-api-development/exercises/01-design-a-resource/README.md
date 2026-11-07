# Exercise 01: Design a Resource

*`00-foundations/09-api-development/exercises/01-design-a-resource/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Before writing endpoints, you need to identify the core resources in an application domain.

## What You Need to Build

Read the following product description for an **Event Ticketing App**:

> Organizers create events with a title, venue, date, and capacity. Attendees register with their name and email, then book tickets for an event. A ticket belongs to one event and one attendee, and has a status (`valid` or `cancelled`).

Create a `design.md` file in your own workspace and:

1. List the core resources as plural nouns.
2. List 4–6 attributes for each resource with their JSON types.
3. Draw the relationships between the resources.
4. Identify at least one internal detail (such as `organizer_password_hash` or `payment_gateway_secret`) that should never be exposed by the API.

## Concepts You'll Need

- [`01-what-is-an-api.md`](../../concepts/01-what-is-an-api.md)
- [`02-designing-api-resources.md`](../../concepts/02-designing-api-resources.md)

## Self Check

Verify your resource list contains only nouns (no verbs like `bookTicket` or `cancelEvent`) and that each resource has a unique `id`.
