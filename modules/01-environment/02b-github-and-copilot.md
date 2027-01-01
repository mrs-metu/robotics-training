# 1.2.2 · Use short Git commands in Bash

You will use three short commands to check projects, fetch updates and update a clean copy of `main`. First try the ordinary Git command. Then teach Bash the shortcut and prove it works in a fresh terminal.

Use **Ubuntu Bash**. Docker users should now be in the VS Code container. Complete [the clone and branch exercise](02a-clone-the-course.md) before starting. The [optional GitHub and Copilot lab](02f-review.md) comes later.

## Check one project the ordinary way

```console
$ cd ~/git/robotics_tutorials
(no output)
```

```console
$ git status --short --branch
## exercise/ada
```

Now move up to the folder holding your projects.

```console
$ cd ..
(no output)
```

```console
$ git status
fatal: not a git repository (or any of the parent directories): .git
```

This is expected in the ordinary `~/git` folder. Git checks the current directory and its parents. It does not visit all the projects **inside** it. That is the job of our Bash helper.

## Load the lab's commands once

A **Bash function** gives a group of commands a short name. The lab keeps these functions in [git_directory_tools.bash](../../tools/git/git_directory_tools.bash). Open that file in VS Code. Read the examples at the top and find `function gstat` near the end.

`cp` copies a file. The first path is the source, the second is the destination. Here we keep a reviewed copy in the Ubuntu home folder so switching Git branches cannot change what your terminal loads. The `-i` option asks before overwriting an existing copy. If asked, stop and check what you already have.

```console
$ cp -i robotics_tutorials/tools/git/git_directory_tools.bash ~/.mrs-git.bash
(no output)
```

In the last exercise `bash report.sh` started a **new** shell which ended after printing its result. Here we want new commands to remain in the **current** shell. That is what `source` does. It runs instructions from a file in the shell you are using. Only source files you trust.

```console
$ source ~/.mrs-git.bash
(no output)
```

Ask Bash what kind of command `gstat` is.

```console
$ type -t gstat
function
```

If you see `alias` or `file`, a command with that name already exists. The helper leaves it alone. Check `type -t gfetch` and `type -t gpull` as well before using them. A blank answer usually means the helper was never loaded in this window.

## Three short commands

**Check.** Type `gsta` and press **Tab**. If more than one command shares that beginning, press Tab twice to list choices or type the final `t`. Press Enter.

```console
$ gstat
robotics_tutorials: exercise/ada  clean  no upstream
```

Read the line from left to right. `robotics_tutorials` is the folder. `exercise/ada` is your active branch. `clean` means there are no pending changes visible to Git. `no upstream` means this personal branch has no designated partner on a server. That is expected.

**Fetch.** Type `gfe`, press Tab, then type a space if Bash did not add one. Type `rob` and press Tab. The helper completes the name from `~/git` even if you are in another folder. Check the whole line before you press Enter.

```console
$ gfetch robotics_tutorials
robotics_tutorials: exercise/ada  clean  no upstream
```

A fetch asks GitHub for new history. It updates what Git knows about `origin/main` and `origin/solution`. Your open files stay the same. The output can look identical to the previous line.

**Pull.** Try `gpu` and Tab. If Bash lists several commands, type `gpul` and press Tab again. Complete the project name with `rob` and Tab. Check that the command matches the line below, then press Enter.

```console
$ gpull robotics_tutorials
robotics_tutorials: skip: on exercise/ada, expected main
```

The skip is intentional. The helper updates a clean `main` branch only when Git can move it directly forward to the lab version. This is a **fast-forward**. If you have local commits, unfinished changes or a different branch, it leaves your work alone. It never switches branches, creates a commit or pushes your work.

| What you press | Command when the prefix is unique | What it does |
|---|---|---|
| `gsta` then Tab | `gstat` | Inspect all immediate projects in `~/git` locally |
| `gfe` then Tab, `rob` then Tab | `gfetch robotics_tutorials` | Refresh the lab history |
| `gpu` then Tab, `rob` then Tab | `gpull robotics_tutorials` | Update a clean local `main` if possible |

## Keep the commands after you close the terminal

Open a second Ubuntu Bash terminal. Before changing any settings ask it to identify `gstat`.

<!-- terminal-start: ~ -->

```console
$ type -t gstat
(no output)
```

Your first window learned the function. The second one did not. A file called **`.bashrc`** in your home folder supplies instructions to new interactive, non-login Bash shells, such as the usual Ubuntu terminal. The leading dot makes it hidden from a plain `ls`.

```console
$ ls -a ~
.  ..  .bashrc  .mrs-git.bash  …  git
```

In VS Code choose **File → Open File** and enter the full path to your own `.bashrc`, for example `/home/ada/.bashrc` or `/home/vscode/.bashrc`. If unsure, use the home path you get from `echo "$HOME"`. In Docker edit the file inside the container. If it does not exist, create a text file by that name in your Ubuntu home.

**In the editor**, keep the existing text and add this line at the bottom of `~/.bashrc` once. Save the file.

```bash
source ~/.mrs-git.bash
```

Saving the file does not change a shell already open. In the second terminal, ask Bash to read the updated file now.

```console
$ source ~/.bashrc
(no output)
```

```console
$ type -t gstat
function
```

Open a **third** terminal. Run `gstat` immediately. Bash has already read `.bashrc` for you.

```console
$ gstat
robotics_tutorials: exercise/ada  clean  no upstream
```

If the new window does not see the changes, check whether you saved the correct file and opened Ubuntu Bash. After a container rebuild, repeat the copy and setup if the home folder was recreated. To remove these settings later, remove only the lines you added and open a fresh terminal.

**Why keep a copy?** To update the helper after a course change, review the new file, repeat the `cp -i` step from `~/git` and open a new terminal. You never have to start Python to check or update your projects.

[How Bash starts](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) · [Git status](https://git-scm.com/docs/git-status) · [Git fetch](https://git-scm.com/docs/git-fetch)

---

[Module contents](README.md) · [Course overview](../../README.md)
