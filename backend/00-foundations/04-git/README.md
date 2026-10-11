# 04 - Git

*`00-foundations/04-git/`, part of [Unslop](https://github.com/sage9705/unslop): don't be a vibe coder forever.*

## Overview

This section teaches your programs to remember themselves.

Everything you built in `01-programming`, `02-terminal`, and `03-files-and-data` exists only while a process runs or while a file sits on disk. None of it remembers how it got there. Git changes that. Git records every change you make, so you can look back, compare, and return to any earlier state. It is the safety net that makes everything else safe to change.

Every concept here builds on the shop you already know. You will track the shop's code as it grows, branch to try ideas without breaking what works, merge those ideas back in, and recover when something goes wrong.

---

## Why This Matters

Without version control, every change is permanent and every experiment is risky. You save a file, realize it broke something, and have no way back. You copy a folder to `shop-backup-Monday` and `shop-backup-Tuesday`, then forget which one has the fix. Git replaces all of that with a single question you can always answer: what changed, when, and why?

More importantly, git makes branching cheap. You can try a new feature on its own branch, keep `main` working the whole time, and only merge when the new code is genuinely ready. That is how real software is built.

---

## What You'll Learn

| Area | Topics |
|---|---|
| **Version Control** | what version control is, what git is, repository vs working directory |
| **Tracking Changes** | changes and diffs, staging area, commits, git history |
| **Collaboration** | branches, merging, merge conflicts, remotes, push pull fetch |
| **Safety** | .gitignore, recovering from mistakes |

---

## Learning Path

```mermaid
flowchart TD
    A[What Is Version Control] --> B[What Is Git]
    B --> C[Repository & Working Directory]
    C --> D[Changes & Diffs]
    D --> E[Staging Area]
    E --> F[Commits]
    F --> G[Git History]
    G --> H[Branches]
    H --> I[Merging]
    I --> J[Merge Conflicts]
    J --> K[Remotes & Remote Repositories]
    K --> L[Push Pull & Fetch]
    L --> M[gitignore]
```

Each concept builds on the one before it. You need to understand commits before branches, branches before merging, and merging before remotes.

---

## Where This Fits

`04-git/` follows `03-files-and-data/` inside `00-foundations/`. It draws on both earlier sections. From `01-programming`, it assumes functions and files. From `03-files-and-data`, it assumes you can read and write files and work with paths. It does not assume you have ever used git before.

---

## How to Learn

For each concept, follow the same loop:

1. **Understand** what git is doing under the hood.
2. **Try it** on a real repository, then run `git status` and `git log` to see what changed.
3. **Break it on purpose**: commit something you should not have, create a conflict, push to the wrong branch.
4. **Fix it**, and notice exactly what changed.

Git fails in quiet ways. A commit with no message still succeeds. A push can be rejected without telling you why. Looking at `git status` after every command builds the habit that catches those.

---

## Getting Unstuck

The official [Git documentation](https://git-scm.com/doc) is thorough. The [`git-scm.com/book`](https://git-scm.com/book) is the best place to start.

The quickest check of all is `git status`. Whatever git is doing, `git status` tells you the truth about your working tree, your staging area, and your branch.

---

## What You Should Be Able to Do

By the end of this section, you should be able to:

- initialize a git repository and make your first commit
- explain the difference between the working directory, the staging area, and the repository
- stage and commit changes with clear, focused messages
- view history with `git log` and inspect changes with `git diff`
- create branches, switch between them, and merge them back
- resolve a merge conflict by editing the file and staging the result
- clone a remote, push your commits, and pull changes
- use `.gitignore` to keep build artifacts and secrets out of your repository
- recover from mistakes with `git restore`, `git revert`, and `git commit --amend`

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | the mental models and the commands, from version control through gitignore |
| `workflow/` | end-to-end patterns for real work: starting a project, small commits, branches, syncing, recovering |
| `examples/` | four complete, walk-through repositories demonstrating each core flow |
| `exercises/` | six practice repositories you build yourself |
| `debugging/` | broken repositories reported as symptoms, to investigate and fix |
| `checkpoint.md` | a self check, with a new task you complete on your own |

---

## The Real Goal

The most important thing you're learning here goes beyond git commands:

> Can you look at any point in your project's history and know exactly what changed, why, and who changed it?

Every backend system carries that same question. Databases, APIs, deployments. They all produce history you need to read and trust. Git is where you learn to read history before you ever touch a production system.

---

## Completion

You're ready to move on once you can initialize a repository, make small commits, branch and merge, resolve conflicts, work with a remote, and recover from mistakes without looking anything up.

**Next:** the next module in the Foundations path, where everything you build gets git's protection by default.
