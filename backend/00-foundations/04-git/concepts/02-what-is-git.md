# What Is Git

*`00-foundations/04-git/concepts/02-what-is-git.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Git is a version control system. But what makes it different from just saving copies of files? And what does it actually store?

---

## Snapshots, Not Diffs

Many version control systems store changes as diffs: a list of line-by-line differences from one version to the next. Git does not. Git stores **snapshots**. Every commit is a complete picture of every tracked file at that moment.

If a file did not change between two commits, git does not store it twice. It links to the same data. That makes commits cheap and history fast, no matter how large the project grows.

Think of it like this: instead of storing a recipe as "add one more egg" and "remove one cup of flour," git stores the full recipe every time, but only keeps one copy of the pages that did not change.

---

## The Three Trees

Git works with three copies of your project at any moment:

1. **The working directory**: the files you see and edit on disk right now.
2. **The staging area** (also called the index): the changes you have marked as ready to commit.
3. **The repository** (the `.git` folder): every committed snapshot, forever.

You edit files in the working directory. You stage changes with `git add`. You save them permanently with `git commit`. Nothing reaches the repository until you commit it.

---

## Distributed by Default

Git is distributed. Every clone of a repository is a complete copy, with full history. There is no central server you must talk to in order to commit, branch, or view history. You only connect to a remote when you want to share your work or receive someone else's.

That means you can work offline, make ten commits on a branch, and push them all at once when you reconnect. The network is for sharing, not for working.

---

## Where This Shows Up

A `git commit` happens entirely on your machine. No one else sees it until you push. That privacy lets you experiment freely, make mistakes, and rewrite history locally before sharing it. Only when you push does your work become part of the shared timeline.

---

## Try It

Run `git init` in an empty folder. Then run `ls -la .git`. You will see the repository: objects, refs, hooks, config. None of it is your code yet. Your code lives in the working directory. Git's job is to move code from the working directory, through staging, into the repository.

---

## What You Need to Understand

- git stores snapshots, not diffs
- the three trees are the working directory, the staging area, and the repository
- git is distributed: commits are local, and sharing happens only when you push or pull
- nothing is saved permanently until you commit

---

## Exercise

Create a folder, run `git init`, create a file, and run `git status`. Notice git sees the file but says it is untracked. That is git recognizing your working directory without yet recording anything in the repository.

---

## Checkpoint

Explain, in your own words:

1. How is a git snapshot different from a diff?
2. What are the three trees, and which one do you edit in?
3. Why can you commit without being connected to a network?
