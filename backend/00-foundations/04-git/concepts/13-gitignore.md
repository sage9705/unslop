# gitignore

*`00-foundations/04-git/concepts/13-gitignore.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You do not want every file in your folder tracked by git. How do you tell git what to ignore?

---

## What .gitignore Does

A `.gitignore` file lists patterns for files and directories git should not track. Common examples: `__pycache__/`, `.env`, `*.log`, `node_modules/`, `build/`, `.DS_Store`.

When a file matches a `.gitignore` pattern, git treats it as **ignored**. It does not show up in `git status` as untracked, and `git add .` will not stage it. Git simply pretends the file does not exist.

---

## What .gitignore Does Not Do

`.gitignore` only affects untracked files. If a file is already committed to the repository, adding it to `.gitignore` does nothing. Git continues to track it. To stop tracking a file you already committed, you must remove it from the repository with `git rm --cached <file>`, then commit.

That means you should add `.gitignore` early, before you commit files you do not want tracked.

---

## Patterns

```
__pycache__/
*.pyc
.env
*.log
secrets/
```

- `__pycache__/` ignores a directory anywhere in the repository.
- `*.pyc` ignores all files ending in `.pyc`.
- `.env` ignores a specific file by name.
- `secrets/` ignores a directory named `secrets` anywhere.

Comments start with `#`. You can negate a pattern with `!`.

---

## Where This Shows Up

Build artifacts, compiled files, environment variables with secrets, and editor backups do not belong in a repository. They bloat history, leak passwords, and create noise. `.gitignore` keeps them out so your repository holds only source code.

---

## Try It

Create a repository. Create a `.env` file with a fake secret. Add `.env` to `.gitignore`. Commit `.gitignore`. Run `git status` and confirm `.env` does not appear as untracked.

---

## What You Need to Understand

- `.gitignore` lists patterns for files git should not track
- ignored files do not appear in `git status` and are not staged by `git add .`
- `.gitignore` does not untrack files already committed
- add `.gitignore` before committing files you want to keep out

---

## Exercise

Initialize a repository. Create a `.env` file and a `__pycache__` folder. Add patterns to `.gitignore`. Commit `.gitignore`. Run `git status` and confirm neither appears as untracked.

---

## Checkpoint

Explain, in your own words:

1. What does `.gitignore` do to files that match its patterns?
2. Does adding a file to `.gitignore` untrack it if it is already committed?
3. Why should `.gitignore` be created early, before committing unwanted files?
