# Commits

*`00-foundations/04-git/concepts/06-commits.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You staged changes. Now what does committing actually do, and what makes a good commit?

---

## What a Commit Is

A **commit** is a permanent record of the staging area at a moment in time. It stores:

- a complete snapshot of every tracked file
- a message describing what changed and why
- the author and the time
- a reference to the commit that came before it (its parent)

Every commit gets an ID, a 40-character SHA-1 hash like `a1b2c3d4...`. You usually refer to commits by the first seven characters, such as `a1b2c3d`.

---

## Commits Are Snapshots

Each commit is a full snapshot, not a list of changes. If you commit after editing one file, the new commit still contains every other file exactly as they were in the previous commit. Git shares unchanged data between commits to save space.

That means every commit is a complete, restorable state of your project. You can check out any commit and see the project exactly as it was then.

---

## Writing Good Commit Messages

A commit message has two parts: a subject line and an optional body. The subject line is short, under 50 characters, and starts with a verb in the present tense: "Fix checkout total," not "Fixed checkout total" or "fixing checkout."

The body explains why, not what. The diff already shows what changed. The body should say why the change was necessary, what problem it solves, and anything a future reader needs to know.

Good:
```
Add tax to checkout total

Orders in California need 7.25 percent sales tax. The previous
code returned the pre-tax total, which caused customers to be
undercharged at checkout.
```

Bad:
```
fixed stuff
```

Bad:
```
commit
```

---

## Commits Are Local

A commit happens entirely on your machine. It does not require a network, a server, or anyone's approval. You can make ten commits on a branch before pushing any of them. Sharing happens separately, with `git push`.

---

## Where This Shows Up

Every commit is a point you can return to. If you introduce a bug in commit five, you can go back to commit four. If you want to see how a function looked three weeks ago, you find the commit that changed it and look. Commits are the timeline of your project.

---

## Try It

Stage a change and commit it with `git commit -m "Add pricing function"`. Run `git log --oneline` to see the commit listed with its ID and message. Run `git show <commit-id>` to see the full commit: message, author, date, and diff.

---

## What You Need to Understand

- a commit stores a snapshot, a message, an author, a time, and a parent reference
- every commit has a unique ID; use the first seven characters in most commands
- a good commit message has a short subject line and a body that explains why
- commits are local; sharing them requires `git push`

---

## Exercise

Initialize a repository. Make three separate commits, each changing one file and each with a clear subject line and body. Run `git log --oneline` to see all three. Run `git show` on the first commit to see its full details.

---

## Checkpoint

Explain, in your own words:

1. What five things does a commit store?
2. What makes a good commit message subject line?
3. Why should a commit message explain why rather than what?
