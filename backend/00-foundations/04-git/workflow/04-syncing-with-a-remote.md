# Syncing with a Remote

*`00-foundations/04-git/workflow/04-syncing-with-a-remote.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Workflow**

## The Question

You cloned a repository. You made commits. Your teammate made commits. How do you share and stay in sync?

---

## Clone First

```bash
git clone https://github.com/example/shop.git
cd shop
```

This downloads the full repository, checks out one version, and sets up `origin` as the remote.

## Push Your Work

When you are ready to share, push your branch:

```bash
git push origin add-discount
```

If the remote has newer commits, the push is rejected. Fetch first, then integrate, then push.

## Pull Changes

Before starting work each day, pull to get your teammates' changes:

```bash
git pull origin main
```

This fetches and merges. If there are conflicts, resolve them before continuing.

## Fetch First, Then Decide

If you want to see what changed on the remote without merging yet, fetch:

```bash
git fetch origin
git log main..origin/main
```

This shows commits on the remote that you do not have locally. Decide whether to pull or inspect first.

## Where This Fits

Syncing is the heartbeat of teamwork. Push sends your work out. Pull brings the team's work in. Fetch lets you look before you leap. Never push without fetching first if you have not pulled recently.

---

## Try It

Clone a repository. Make a commit and push it. Fetch from the remote. Pull to merge any new changes. Confirm `git status` is clean.

---

## What You Should Be Able to Do

- clone a repository
- push a branch to a remote
- pull changes from a remote
- fetch and inspect remote changes before merging
- handle a rejected push by fetching and integrating first

---

## Exercise

Clone your shop repository. Create a branch, commit on it, and push. Fetch from the remote to check for new commits. Pull to stay in sync. Confirm your branch and `main` are both up to date.

---

## Checkpoint

Explain, in your own words:

1. What does `git clone` set up automatically?
2. What does `git push` do, and when can it be rejected?
3. What is the difference between `git fetch` and `git pull`?
