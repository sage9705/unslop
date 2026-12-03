# Least Privilege

*`00-foundations/13-application-security/concepts/12-least-privilege.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Why shouldn't every user, database account, and API token have full administrator permissions?

---

## Only the Permissions Needed—Nothing More

The **principle of least privilege** means giving every user, process, and service only the minimum access required to do its job:
- A regular task user can edit their own tasks, not delete other users' accounts.
- A read-only reporting script connects with `SELECT`-only database permissions, not `DROP TABLE` privileges.
- Development API keys have no access to production databases.

If a component with minimal privileges is compromised, the **blast radius** is contained.

---

## Where This Shows Up

In `05-databases` and production deployments, separating application database accounts from admin accounts limits what even a bug or injection can damage.

---

## Try It

Suppose an analytics script only generates weekly task counts. What permissions should its database user have, and what should be denied?

---

## What You Need to Understand

- Grant only the minimum permissions necessary for each role, user, and service.
- Least privilege limits damage when something goes wrong or gets compromised.

---

## Checkpoint

1. What does the principle of least privilege mean?
2. Why shouldn't an application's runtime database user also own database schema-admin rights if it doesn't need them?
