# Debugging: Push Rejected

*`00-foundations/04-git/debugging/04-push-rejected/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to push my branch and git rejected it: 'updates were rejected because the remote contains work that you do not have.'"

## Reproduce It

```bash
git push origin main
```

Git prints an error and refuses to push.

## Investigate

The remote has commits you do not have locally. Someone else pushed to the same branch. If you forced your push, you would overwrite their work.

## Fix It

1. Fetch the remote changes: `git fetch origin`.
2. See what you are missing: `git log main..origin/main`.
3. Integrate their changes: `git pull origin main` or `git merge origin/main`.
4. Resolve any conflicts if they arise.
5. Push again: `git push origin main`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Never force-push (`git push --force`) to a shared branch unless you are certain no one else has pulled it. Fetch, integrate, then push.

</details>

## Self Check

```bash
git status
git push origin main
```

`git status` should be clean. The push should succeed.
