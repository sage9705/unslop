# Push Pull and Fetch

*`00-foundations/04-git/concepts/12-push-pull-and-fetch.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You committed locally. Your teammate committed on the remote. How do you exchange work without overwriting each other?

---

## git push

`git push` sends your local commits to a remote. It updates the remote's branch to match yours. If someone else pushed to the same branch after your last fetch, the push is rejected. You must fetch and integrate their changes first.

```
git push origin main
```

This sends your `main` branch to the `origin` remote.

---

## git fetch

`git fetch` downloads commits from the remote without changing your working directory. It updates your remote-tracking branches (like `origin/main`) so you can see what is new. Your files stay exactly as they were.

```
git fetch origin
```

Fetch is safe. It never overwrites your work. It only tells you what changed on the remote.

---

## git pull

`git pull` is `git fetch` followed by `git merge`. It downloads changes from the remote and immediately merges them into your current branch.

```
git pull origin main
```

Pull is convenient but can create a merge commit or a conflict if your local work overlaps with the remote. It is the most common way to stay in sync, but it is worth understanding what it does under the hood.

---

## Push vs Pull vs Fetch

| Command | What it does | Changes your files? |
|---|---|---|
| `git push` | sends your commits to the remote | No |
| `git fetch` | downloads remote commits, updates remote-tracking branches | No |
| `git pull` | fetches then merges into your current branch | Yes |

---

## Rejected Pushes

If the remote has commits you do not have, git rejects your push. This is not an error to ignore. It means someone else's work would be lost if you overwrote the remote. Fetch their changes, merge or rebase, then push again.

---

## Where This Shows Up

You finish a feature and push it. A teammate pulls it and tests it. They fix a bug and push. You pull their fix. This cycle: commit, push, pull, repeat is how teams share work without stepping on each other.

---

## Try It

Clone a repository. Make a commit and push it. Have someone else (or another clone) make a different commit and push. Try to push again. It will be rejected. Fetch, merge, then push successfully.

---

## What You Need to Understand

- `git push` sends your local commits to a remote
- `git fetch` downloads remote changes without touching your files
- `git pull` fetches and merges in one step
- a push can be rejected if the remote has newer commits; you must fetch and integrate first

---

## Exercise

Clone a repository. Make a commit on a branch and push it. Fetch from the remote to see new commits. Pull to merge them into your branch. Confirm `git status` is clean.

---

## Checkpoint

Explain, in your own words:

1. What does `git push` do, and when can it be rejected?
2. What is the difference between `git fetch` and `git pull`?
3. Which of the three commands changes your working directory files?
