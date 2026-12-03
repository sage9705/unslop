# Design Task 04: Basic Threat Modeling

*`00-foundations/13-application-security/design/04-basic-threat-modeling.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

The product team wants to add a **"Share Project by Email"** feature (`POST /projects/{id}/share` with `{"email": "..."}`).

## Your Task

Walk through the 5-step threat model:
1. **What needs protecting?**
2. **Who or what might threaten it?**
3. **How can the feature be reached?**
4. **What could go wrong?** (Think: non-owner sharing someone else's project, spamming 10,000 invite emails, leaking whether an email is registered.)
5. **How will you reduce each risk?**
