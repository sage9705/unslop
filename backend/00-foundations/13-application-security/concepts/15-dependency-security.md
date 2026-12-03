# Dependency Security

*`00-foundations/13-application-security/concepts/15-dependency-security.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When you `pip install` a library, how much code are you actually trusting?

---

## Direct and Transitive Dependencies

Installing one package often pulls in 10–30 **transitive dependencies** (packages that your package depends on). A vulnerability in any of them becomes a vulnerability in your application.

Good dependency habits:
1. **Minimize dependencies:** Don't install a package for 5 lines of code you can write cleanly yourself.
2. **Pin versions / use lockfiles:** Know the exact versions running in production.
3. **Audit and update:** Regularly check for known vulnerabilities (e.g., `pip-audit`) and apply security updates.
4. **Remove unused packages:** Shrink your attack surface.

---

## Where This Shows Up

Notice that `00-foundations` uses Python's standard library for most examples—giving you zero external dependency risk while you learn the fundamentals.

---

## Try It

Check `pip list` in your environment and think about which packages you actually recognize and need.

---

## What You Need to Understand

- Every third-party package (and its transitive dependencies) expands your attack surface.
- Pin versions, audit for known advisories, and remove unused packages.

---

## Checkpoint

1. What is a transitive dependency?
2. Why should you avoid installing packages you don't actually need?
