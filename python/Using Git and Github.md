# Git & GitHub Cheat Sheet

## 1. Initial Setup

| Command | Description |
|---|---|
| `git --version` | Checks installed Git version. |
| `git config --global user.name "Name"` | Sets Git username. |
| `git config --global user.email "email"` | Sets Git email. |
| `git init` | Initializes a new local Git repository. |
| `git clone <url>` | Downloads an existing GitHub repository. |
| `git remote add origin <url>` | Connects local repository to GitHub. |
| `git remote -v` | Displays connected remote repositories. |

**Note:** Use `git clone` for an existing GitHub repository and `git init` when starting locally.

---

## 2. Tracking, Staging & Committing

| Command | Description |
|---|---|
| `git status` | Displays modified, staged and untracked files. |
| `git add <file>` | Stages a specific file. |
| `git add .` | Stages all changes in the current directory and subdirectories. |
| `git commit -m "message"` | Saves staged changes in the local repository. |
| `git rm <file>` | Removes a file and stages its deletion. |
| `git log` | Displays commit history. |
| `git log --oneline` | Displays a compact commit history. |
| `git diff` | Shows unstaged changes. |

**Basic Workflow:**

`Working Directory → Staging Area → Local Repository`

```bash
git add .
git commit -m "Initial commit"
```

---

## 3. Branching & Merging

Branches provide separate lines of development, allowing you to work on features without directly affecting the `main` branch.

### Branch Commands

| Command | Description |
|---|---|
| `git branch` | Lists local branches. |
| `git branch <name>` | Creates a new branch. |
| `git switch <name>` | Switches to an existing branch. |
| `git switch -c <name>` | Creates and switches to a new branch. |
| `git branch -d <name>` | Deletes a merged branch. |

### Merging Commands

| Command | Description |
|---|---|
| `git merge <branch>` | Merges the specified branch into the current branch. |
| `git merge --abort` | Cancels an ongoing merge. |
| `git log --graph --oneline --all` | Displays graphical commit and branch history. |

**Example:**

```bash
git switch -c feature
git add .
git commit -m "Added feature"

git switch main
git merge feature
git branch -d feature
```

---

## 4. Remote Syncing (GitHub)

### Push, Fetch & Pull

| Command | Description |
|---|---|
| `git push origin main` | Uploads local commits to GitHub. |
| `git push -u origin main` | Pushes and sets upstream tracking. |
| `git fetch` | Downloads remote updates without integrating them. |
| `git pull` | Fetches and integrates remote updates. |

**Remember:**
- Push = Local → GitHub
- Fetch = Downloads updates without merging.
- Pull = Fetch + Integrate (usually merge).

---

## 5. Undoing & Restoring

| Command | Description |
|---|---|
| `git restore <file>` | Discards unstaged changes in a file. |
| `git restore --staged <file>` | Removes a file from staging without deleting changes. |
| `git reset --soft HEAD~1` | Undoes last commit but keeps changes staged. |
| `git reset --mixed HEAD~1` | Undoes last commit but keeps changes unstaged. |
| `git reset --hard HEAD~1` | Undoes last commit and discards associated changes. |
| `git revert <commit-id>` | Creates a new commit that reverses an earlier commit. |

**Important:**
- `reset` rewrites local history.
- `revert` is generally safer for undoing commits already pushed to GitHub.
- `reset --hard` can permanently discard work.

---

## 6. Additional Useful Commands

| Command | Description |
|---|---|
| `git stash` | Temporarily saves uncommitted changes. |
| `git stash pop` | Restores the latest stash and removes it from the stash list. |
| `git stash list` | Displays saved stashes. |
| `git cherry-pick <commit-id>` | Applies a specific commit to the current branch. |
| `git show <commit-id>` | Displays details of a commit. |
| `git reflog` | Displays the history of local HEAD and branch movements. |

---

## 7. .gitignore

A `.gitignore` file tells Git which untracked files and folders to ignore.

**Example:**

```gitignore
# Python cache
__pycache__/
*.pyc

# Virtual environments
venv/
.venv/

# Environment variables
.env

# VS Code
.vscode/
```

**Note:** `.gitignore` does not automatically stop tracking files that have already been committed.

---

## 8. Regular Development Workflow

These are the commands you'll use most frequently while working on projects.

```bash
# Check changes
git status

# Stage changes
git add .

# Commit changes
git commit -m "Updated project"

# Upload to GitHub
git push

# Download and integrate remote updates
git pull
```

**Learning Priority:**
1. `add`, `commit`, `status`, `push`, `pull`
2. Branching and merging
3. Fetch and merge conflicts
4. Restore, reset, revert and stash
5. Rebase and cherry-pick