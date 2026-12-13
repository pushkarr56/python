# Using git and github.
**Intial Steps (SETUP)** <br>
`git clone <url>` -- This is command for linking the GitHub repo with Git. Type  in terminal of VSCode <br>
`git remote add <url(https)>` - Links remote repo with local VS Code
---
**Tracking, Staging, Committing** <br>
---
`git init` -- Creates a hidden .git file <br>
`git status` --  Displays modified files in the repo. <br>
`git add .` --  Stages all the changes present in the current directory. Basically saves every change done in VS Code locally. <br>
`git commit -m "Name the commit"` -- Permanently saves all the changes to local repo. <br>
`git rm <file>` --  Removes any file <br>
`git log ` --  view commit history <br>
`git log oneline` --  Displays a compact one line summary of each commit with shortened Commit IDs <br>
---
**Branching, Merging and Inspecting History** <br>
---
Branches provide isolated lines of development so you can build and test features without affecting the `main` branch. <br>
`git branch` -- Lists all local branches and marks active branch with *. <br>
`git branch <name>` --  Creates a new branch inherting the exact state ogf your current branch. <br>
**MORE COMMANDS** <br>
1. <br>
2. <br>
3. <br>
---
## Remote Syncing (GITHUB) <br>
**Push, Fetch and Pull** <br>
`git remote -v` -- Checks if remote repository is configured with github or not. If nothing appears then confirms that it isn't configured. <br>
`git push <repo/folder(here python)> <branch>` -- uploads local commits to github directly. <br>
`git fetch` --  downloads remote updates without modifying local files. <br>
`git pull` --  performs a `git fetch` followed by `git merge` to update local files immediately. <br>
---
**Undoing, Restoring** <br>
`git restore` -- Reverts uncommitted changes back to last commit. <br>
`git reset` -- Undoes the latest commit. <br>