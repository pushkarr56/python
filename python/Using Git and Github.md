# Using git and github.
## Intial Steps (SETUP)
`git clone <url>` -- This is command for linking the GitHub repo with Git. Type  in terminal of VSCode
---
## Tracking, Staging, Committing
`git init` -- Creates a hidden .git file
`git status` --  Displays modified files in the repo.
`git add .` --  Stages all the changes present in the current directory. Basically saves every change done in VS Code locally.
`git commit -m "Name the commit"` -- Permanently saves all the changes to local repo.
`git rm <file>` --  Removes any file
`git log ` --  view commit history
`git log oneline` --  Displays a compact one line summary of each commit with shortened Commit IDs
---
## Branching, Merging and Inspecting History
Branches provide isolated lines of development so you can build and test features without affecting the `main` branch. 
`git branch` -- Lists all local branches and marks active branch with *.
`git branch <name>` --  Creates a new branch inherting the exact state ogf your current branch.
### MORE COMMANDS
1
2
3
---
## Remote Syncing (GITHUB)
#### Push, Fetch and Pull
`git remote -v` -- Checks if remote repository is configured with github or not. If nothing appears then confirms that it isn't configured. 
`git push <repo/folder(here python)> <branch>` -- uploads local commits to github directly
`git fetch` --  downloads remote updates without modifying local files.
`git pull` --  performs a `git fetch` followed by `git merge` to update local files immediately. 
---
## Undoing, Restoring
`git restore` -- Reverts uncommitted changes back to last commit.
`git reset` -- Undoes the latest commit.