# First Repository

*`00-foundations/04-git/examples/01-first-repository/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Walks through creating a git repository from scratch: `git init`, configuring identity, adding `.gitignore`, staging files, and making the first commit. The result is a repository with one commit on `main`.

## Concepts It Demonstrates

- [`01-starting-a-project.md`](../../workflow/01-starting-a-project.md), initializing a repository and making the first commit
- [`05-staging-area.md`](../../concepts/05-staging-area.md), staging files before committing
- [`13-gitignore.md`](../../concepts/13-gitignore.md), keeping unwanted files out

## How to Run

```bash
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
echo "__pycache__/" > .gitignore
git add README.md shop.py .gitignore
git commit -m "Initial commit: shop tracker"
```

## Sample Output

```
[main (root-commit) a1b2c3d] Initial commit: shop tracker
 3 files changed, 12 insertions(+)
 create mode 100644 README.md
 create mode 100644 shop.py
 create mode 100644 .gitignore
```

## Try Changing

- Add another source file and commit it as a second commit.
- Edit `.gitignore` to also exclude `.env`, stage, and commit.
- Run `git log --oneline` to confirm both commits appear.
