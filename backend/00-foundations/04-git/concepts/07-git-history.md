# Git History

*`00-foundations/04-git/concepts/07-git-history.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You have made ten commits. How do you look at them? How do you find the one that introduced a bug?

---

## Viewing History with git log

`git log` shows the commit history, newest first. Each entry shows the commit ID, author, date, and message. `git log --oneline` shows just the ID and subject line, which is usually all you need.

```
a1b2c3d Add tax to checkout total
e3f4g5h Fix pricing calculation
i5j6k7l Initial commit
```

---

## Walking Backward

History is a chain, not a list. Each commit points to its parent. `git log` follows that chain backward from the current commit to the very first. You cannot use `git log` to see future commits. There are none. History only grows forward; you view it backward.

---

## Inspecting a Single Commit

`git show <commit-id>` displays everything about one commit: the message, author, date, and the full diff of what changed. Use it when `git log --oneline` tells you a commit looks relevant and you need to see the details.

---

## Comparing Commits

`git diff <commit-a> <commit-b>` shows everything that changed between two commits. Use it to see how a file evolved, or to confirm that a feature branch matches `main` before merging.

`git diff <commit-id> -- <file>` shows changes to one file across one commit.

---

## History Is Local

All of this happens offline. `git log`, `git show`, and `git diff` read from `.git` on your machine. You do not need a remote, a network, or a server to browse your project's history.

---

## Where This Shows Up

When a bug appears, you use `git log` to find when it started. You use `git show` to see what that commit changed. You use `git diff` to compare the broken version against the last working version. History is how you diagnose problems instead of guessing.

---

## Try It

Make three commits. Run `git log --oneline` to see them. Run `git show` on the middle commit. Run `git diff` between the first and third commits to see everything that changed across both.

---

## What You Need to Understand

- `git log` shows history, newest first; `git log --oneline` is the short form
- each commit points to its parent; history is a chain viewed backward
- `git show <commit-id>` displays one commit's full details
- `git diff <commit-a> <commit-b>` compares two commits
- all history commands work locally, without a network

---

## Exercise

Initialize a repository. Make five commits. Use `git log --oneline` to list them. Use `git show` on the second commit. Use `git diff` between the first and fifth commits.

---

## Checkpoint

Explain, in your own words:

1. What does `git log --oneline` show that `git log` does not?
2. How does git know the order of commits?
3. What does `git show <commit-id>` display?
