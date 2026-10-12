# Remotes and Remote Repositories

*`00-foundations/04-git/concepts/11-remotes-and-remote-repositories.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Your commits are local. How do you share them with another computer, or with a team?

---

## What a Remote Is

A **remote** is a short name for another copy of your repository, usually on a server. The default name is `origin`. When you clone a repository, git automatically sets up `origin` to point back to the server you cloned from.

A remote is not special. It is just another repository that happens to live somewhere else. Your local repository has full history. The remote has full history. They are equals, except for where they live.

---

## Cloning

`git clone <url>` copies a remote repository to your machine. It downloads every commit, every branch, and every tag. It checks out one version into your working directory and sets up `origin` as the remote.

After cloning, you have a complete repository. You can commit, branch, and view history entirely offline.

---

## Where Remotes Fit

Your local repository is where you work. The remote is where you share. You send your commits to the remote with `git push`. You receive commits from the remote with `git fetch` or `git pull`. The remote does not know about your work until you push, and you do not know about the remote's work until you fetch or pull.

---

## Multiple Remotes

You can have more than one remote. You might have `origin` for your own fork and `upstream` for the original project you forked from. Each remote is just a name and a URL.

---

## Where This Shows Up

You clone a project, fix a bug locally, commit, and push to `origin`. A teammate pulls your fix. Their local repository now has your commit. Without the remote, your fix would be trapped on your machine.

---

## Try It

Clone a repository. Make a commit. Run `git remote -v` to see the configured remotes. Push your commit with `git push origin main`. Confirm the commit now exists on the remote.

---

## What You Need to Understand

- a remote is a named copy of your repository on another machine
- `origin` is the default remote name, set up automatically when you clone
- `git clone` copies a remote repository to your machine with full history
- your local repository and the remote are independent until you push or pull

---

## Exercise

Clone a sample repository. Create a branch, commit on it, and push the branch to the remote. List your remotes with `git remote -v`.

---

## Checkpoint

Explain, in your own words:

1. What is a remote, and what is the default name for it?
2. What does `git clone` copy, and what does it set up automatically?
3. What is the difference between your local repository and a remote?
