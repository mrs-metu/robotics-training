# 1.2 · Navigate the terminal and make your first Git commit

Open the folder containing the course README in VS Code. Start a Bash terminal there. Set the path once in each terminal. It stays valid as you move between directories.

```bash
export LAB="$PWD"
pwd
ls -la
test -f "$LAB/README.md" && test -d "$LAB/modules" && echo "Course folder found"
. /etc/os-release
echo "$PRETTY_NAME"
sudo apt update
sudo apt install git curl locales software-properties-common
```

## Find the right file

| Location or command | What to look for |
|---|---|
| `cd ~`, then `pwd` | The current user's home directory. This may differ from the mounted project directory. |
| `cd "$LAB"`, then `ls -a` | The project and its hidden configuration files. |
| `/usr/bin` | Executables. Try `command -v git`. |
| `/usr/include` | System header files. |
| `/usr/lib` | Libraries and architecture-specific subdirectories. |
| `/opt/ros/jazzy` | The ROS 2 installation you will create in Lesson 1.5. |

Use Tab to complete names, Ctrl+R to search command history, Ctrl+C to interrupt a foreground process and `cd -` to return to your previous directory. Split the VS Code terminal into three views. Label them **Simulation**, **Control** and **Measurement**. Change the current directory in one view and explain why the other two stay where they were.

## Learn Git in a separate practice folder

Run the following block once in a fresh practice directory. Your exercises stay separate from the course history. If you already used this folder, choose a new name before starting.

```bash
mkdir -p "$LAB/practice"
mkdir "$LAB/practice/git-basics" && cd "$LAB/practice/git-basics"
pwd
```

Check that the printed directory ends in `practice/git-basics`. Initialize a local repository there.

```bash
git init -b main
git status
git config user.name
git config user.email
```

If needed, set your identity in this practice repository with `git config user.name "Your Name"` and `git config user.email "your-address@example.org"`, substituting your own details. Then make two commits.

```bash
echo "MRS experiment notebook" > NOTES.md
git add NOTES.md
git diff --cached
git commit -m "Start experiment notebook"
git switch -c first-test
echo "First run" >> NOTES.md
git diff
git add NOTES.md
git commit -m "Record first experiment"
git switch main
git merge --ff-only first-test
git log --oneline
cd "$LAB"
```

## Keep your own course changes

A Git clone already contains history. Use your personal branch for experiments. A downloaded ZIP has no Git history. If you want local version tracking for that copy, first verify that `git rev-parse --show-toplevel` does not point to an enclosing repository. From the extracted root, run `git init -b main`, review `git status`, stage the supplied course files and create an initial commit. Review [.gitignore](../../.gitignore) before adding files. Only work on your own copy.

**Independent check.** From the practice repository, find the first version of the notebook with `git show HEAD~1:NOTES.md`. Explain how the working tree, staging area and commit differ.

---

[Module contents](README.md) · [Course overview](../../README.md)
