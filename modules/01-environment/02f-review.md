# 1.2.5 · Update your projects and review your work

You can come back to this page after your first programming exercise. The first two sections are useful when the lab updates the course. Publishing a branch and using Copilot are optional.

## Update the lab copy without losing your work

Use a fresh Ubuntu Bash window. In [Lesson 1.2.2](02b-github-and-copilot.md) you installed the lab's short commands. `gstat` works from anywhere. Some Git commands on this page need to run inside the project, so start there.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

```console
$ gstat
robotics_tutorials: exercise/ada  clean  no upstream
```

If you see `dirty`, inspect your changes and finish the work you want to keep before switching. Stop running any programs that use the project. With a clean project, return to the local lab branch. Use your own branch name when you switch back.

```console
$ git switch main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

Fetch the newest information. Here is an **example when the lab has added two commits**. `+0` means no extra local commits and `-2` means two commits behind. A freshly updated copy normally shows `+0 -0`.

```console
$ gfetch robotics_tutorials
robotics_tutorials: main  clean  origin/main +0 -2
```

Now bring the lab copy forward. If there were no changes, the reply will instead say `up to date`. A skip means the helper chose to leave the files untouched.

```console
$ gpull robotics_tutorials
robotics_tutorials: advanced 2 commit(s) to a5b107d9fc
```

**When you have more than one repository**, check the list with `gstat` first. If you want to update all listed projects and trust their sources, the following optional command applies the same checks to each. It skips linked folders, including the Docker shortcut. Give their names explicitly as above.

```console
$ gpull --all
robotics_tutorials: up to date
wheel-driver: skip: on exercise/ada, expected main
```

Switch back. Updating `main` leaves your personal branch where you last saved it.

```console
$ git switch exercise/ada
Switched to branch 'exercise/ada'
```

A **merge** brings changes from another branch into your current one. If you want the lab's updates in your exercise, check that `gstat` shows your clean exercise branch first, then merge `main`. This example shows what happens if there was nothing new.

```console
$ git merge main
Already up to date.
```

If both branches changed the same lines, Git may report a **conflict**. Read `git status`. If you began with a clean working folder and want to cancel an unfinished merge, use the following command **only while that merge is in progress**.

```console
$ git merge --abort
(no output)
```

## Read the lab solution without changing branches

First finish an exercise and explain your result. `origin/solution` is Git's local record of the lab's published answer branch. Refresh the record from GitHub.

```console
$ gfetch robotics_tutorials
robotics_tutorials: exercise/ada  clean  no upstream
```

You can inspect one file from that branch without switching. The colon in the command separates the branch from the file path.

```console
$ git --no-pager show origin/solution:solutions/README.md
# Worked solutions · MRS robotics programming
…
```

```console
$ git branch --show-current
exercise/ada
```

For a side-by-side review, a [worktree](https://git-scm.com/docs/git-worktree) gives another folder to the same Git repository. Start with an unused destination outside the course folder. `--detach` opens the reference copy at a specific commit. Make your edits in your original exercise branch.

```console
$ git worktree add --detach ~/training-reference origin/solution
Preparing worktree (detached HEAD …)
HEAD is now at …
```

Open the reference in a separate VS Code window. When you finish, close that window. Remove the clean reference checkout from your original terminal. If Git reports changes, inspect and keep anything you need first.

```console
$ git worktree remove ~/training-reference
(no output)
```

## Optional · Review a branch on your own GitHub account

A **fork** is your own GitHub copy of the lab project. A **push** sends commits to a server. A **pull request** is a place to review proposed changes before merging them. You can practise locally without publishing anything.

If you do want a public review, [fork the course](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project). Review your changes and commit identity for private information. In your local course clone, give your fork a second remote name, `mine`. Replace `YOUR-USERNAME` with your own GitHub username. Leave `origin` pointing to the lab.

```console
$ git remote add mine https://github.com/YOUR-USERNAME/robotics_tutorials.git
(no output)
```

```console
$ git remote get-url mine
https://github.com/YOUR-USERNAME/robotics_tutorials.git
```

Check what your exercise adds to the project since it split from `main`. The three dots select the changes on your side.

```console
$ git --no-pager diff --stat origin/main...HEAD
 examples/programming/check_encoder.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

If the destination and contents are correct and you want to publish, push your own branch. GitHub may ask you to [authenticate](https://docs.github.com/en/get-started/git-basics/about-remote-repositories). The `-u` option makes the branch on your fork the upstream of your local exercise branch.

```console
$ git push -u mine exercise/ada
…
 * [new branch]      exercise/ada -> exercise/ada
branch 'exercise/ada' set up to track 'mine/exercise/ada'.
```

On GitHub [open a draft pull request](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request). Choose **your fork** on both sides. The base is `main`. The comparison branch is `exercise/ada`. GitHub may suggest the lab as the destination, so check both names before submitting. In **Files changed**, locate the one line you edited.

## Optional · Use Copilot to check a prediction

Complete your own attempt first. Review [Copilot in VS Code](https://code.visualstudio.com/docs/setup/copilot) and check what your account allows. Only use public practice files here.

1. Open the encoder test. Before asking a question, predict the angle for −512 counts. Start a test case. Inspect any inline suggestion. **Tab** in this editor can accept generated code. **Esc** dismisses it. In the Bash terminal, Tab completed existing names.
2. Attach the encoder and its test to chat. Ask “Which file defines the default number of counts per turn? Point to one line and explain how changing it would affect my test. Do not edit files.”
3. Check the answer yourself. `git grep` searches files Git tracks. `-n` includes line numbers.

```console
$ git --no-pager grep -n 4096 -- examples/programming/py/src
examples/programming/py/src/lab_encoder/__init__.py:7:    def __init__(self, counts=4096):
```

A local agent may edit files and run commands. Review proposed actions and inspect the resulting changes with Git. On a personal draft, [Copilot code review](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review) can offer comments. A [cloud agent](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github) can propose a pull request. Check the lab's [repository instructions](../../.github/copilot-instructions.md) and explain why a remote test cannot confirm your local robot is moving.

**Finish independently.** Close chat. Locate the conversion, explain the units and repeat the test from a fresh terminal. Show which files changed and where a push would go.

---

[Module contents](README.md) · [Course overview](../../README.md)
