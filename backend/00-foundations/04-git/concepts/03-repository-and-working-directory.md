# Repository and Working Directory

*`00-foundations/04-git/concepts/03-repository-and-working-directory.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

When you run `git init`, what actually changes on disk? And what is the difference between the files you see and the history git keeps?

---

## The Working Directory

The **working directory** is the folder you are sitting in. It holds the files you can open, edit, and delete. If you are working on the shop catalog, the working directory holds `catalog.txt`, `pricing.py`, and everything else you can see in your file browser.

The working directory is yours. Git does not protect it. You can overwrite a file, delete it, or rename it, and git will not stop you. Git only watches what happens.

---

## The Repository

The **repository** lives inside `.git`, a hidden folder at the root of your project. It contains every committed snapshot, every branch, every tag, and every configuration setting. Nothing in `.git` is meant to be edited by hand.

When you run `git init`, git creates `.git` in the current folder. From that moment, that folder is a git repository. Everything inside it, except `.git`, is the working directory.

---

## Repository vs Working Directory: An Example

```
shop-catalog/
  .git/                <-- the repository (history, config, branches)
  catalog.txt          <-- working directory
  pricing.py           <-- working directory
  README.md            <-- working directory
```

Edit `catalog.txt` in the working directory. Git notices the file changed, but the repository still holds the old version. Only when you `git add` and `git commit` does the repository record the new version.

---

## The .git Folder Is the Project

If you delete the working directory files but keep `.git`, you can restore everything. If you delete `.git` but keep the working directory, you lose all history: commits, branches, and the ability to go back. The working directory is replaceable. The repository is not.

---

## Where This Shows Up

When you clone a remote repository, git copies the entire `.git` folder (and its history) to your machine, then checks out one version into your working directory. You have the full history locally, even though you only see one version of the files.

---

## Try It

Run `git init` in a folder. Create a file and commit it. Now delete the file from the working directory. Run `git status`. Git knows the file is gone because the working directory no longer matches the repository. Run `git restore <file>` to bring it back from the repository.

---

## What You Need to Understand

- the working directory holds the files you see and edit
- the repository, in `.git`, holds every committed snapshot
- git does not protect your working directory from accidental edits or deletions
- deleting `.git` destroys history; deleting working directory files does not

---

## Exercise

Initialize a repository. Create and commit a file. Delete the file from the working directory. Restore it from the repository using `git restore`. Confirm the file is back exactly as it was committed.

---

## Checkpoint

Explain, in your own words:

1. What is the working directory, and where does it live?
2. What is the repository, and where does it live?
3. What happens if you delete `.git`, and what happens if you delete a working directory file?
