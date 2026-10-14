# Exercise: Work with a Remote

*`00-foundations/04-git/exercises/06-work-with-a-remote/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice cloning, pushing, fetching, and pulling with a remote repository.

## What You Need to Build

Starting from your repository:

1. Create a remote repository (empty, no README).
2. Add it as a remote with `git remote add origin <url>`.
3. Push your `main` branch: `git push origin main`.
4. Create a branch `add-feature`, commit on it, and push it: `git push origin add-feature`.
5. Make a different commit directly on the remote (or from another clone).
6. Fetch: `git fetch origin`.
7. Pull to merge: `git pull origin main`.

## Concepts You'll Need

- [`04-syncing-with-a-remote.md`](../../workflow/04-syncing-with-a-remote.md)
- [`11-remotes-and-remote-repositories.md`](../../concepts/11-remotes-and-remote-repositories.md)
- [`12-push-pull-and-fetch.md`](../../concepts/12-push-pull-and-fetch.md)

## Self Check

```bash
git remote -v
git status
```

`git remote -v` should show your remote. `git status` should be clean.

## Verify

Run from inside the folder:

```bash
git remote -v
git branch -a
git log --oneline
```

You should see your remote listed, your branch tracked remotely, and a coherent commit history.
