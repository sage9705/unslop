# Starting a Project

*`00-foundations/04-git/workflow/01-starting-a-project.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Workflow**

## The Question

You have a folder of code. How do you turn it into a git repository and make your first commit?

---

## Initialize the Repository

Run `git init` inside your project folder. This creates the `.git` folder and turns the directory into a repository. Nothing is tracked yet. Your files are all untracked.

```bash
git init
```

## Configure Your Identity

Git records who made each commit. Set your name and email before your first commit:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Use `--global` to set it for every repository on your machine. Omit it to set it for just this one.

## Add a .gitignore Early

Before you commit anything, create `.gitignore` to keep build artifacts, secrets, and editor files out of the repository. Commit it first so nothing unwanted ever gets tracked.

## Stage and Commit

Add the files you want to track, then commit:

```bash
git add README.md shop-catalog.py
git commit -m "Initial commit: shop catalog and pricing"
```

Your repository now has one commit on `main`. Run `git log --oneline` to confirm.

## What to Commit on Day One

Commit the source code, configuration files, documentation, and `.gitignore`. Do not commit dependencies, build output, database files, or environment files with secrets. Those belong in `.gitignore`.

## Where This Fits

Starting a project with git from the beginning means every change is recorded from the first line of code. You never have to wonder what the original version looked like.

---

## Try It

Create a folder, add a README.md, run `git init`, configure your identity, create a `.gitignore`, stage both files, and commit. Run `git status` and `git log --oneline` to verify.

---

## What You Should Be Able to Do

- initialize a git repository in any folder
- configure your user name and email
- create a `.gitignore` before the first commit
- stage files and make the first commit
- verify with `git status` and `git log --oneline`

---

## Exercise

Create a new folder for a shop inventory tracker. Add a README.md describing the project. Initialize a git repository, configure your identity, add a `.gitignore` that excludes `__pycache__/` and `.env`, and make your first commit. Verify with `git log --oneline`.

---

## Checkpoint

Explain, in your own words:

1. What does `git init` create, and where?
2. Why set `user.name` and `user.email` before committing?
3. Why commit `.gitignore` before anything else?
