# 1.2 · Save your first version with Git

If you changed the heading in `report.sh` yesterday, how could you see exactly what changed today? You could keep a folder of copies called `report-final.sh` and `report-final-2.sh`. **Git** lets you record a sequence of snapshots of the same files and attach a short explanation to each one.

This lesson runs entirely on your computer. **GitHub** is a website where people can share a Git project. We will use it in [the next lesson](02a-clone-the-course.md). Finish [the file exercise](01c-files-and-scripts.md) first.

## Check whether Git is available

In your usual Bash terminal, ask for the installed version.

```console
$ git --version
git version 2.43.0
```

Any recent version from 2.28 onward supports the commands below. If you see a version, continue at **Find your practice files**.

**If Git is missing on Ubuntu**, use Ubuntu's package manager, APT, to install it. `sudo` asks to run one command with administrator privileges. If it asks for your Ubuntu password, the screen stays blank as you type. Press Enter when finished. The symbol `…` in an example means some lines have been omitted.

```console
$ sudo apt update
…
Reading package lists... Done
…
```

This refreshed Ubuntu's list of available software. Now install Git. Read the proposed changes. If asked to continue, type `y` and press Enter.

```console
$ sudo apt install git
…
Setting up git (1:2.43.0-…) ...
…
```

**Other hosts.** Windows users can open Git Bash from [Git for Windows](https://gitforwindows.org/). A Mac may prompt you to install the command line developer tools. Follow the [Git installation guide](https://git-scm.com/install/) for your system, reopen the terminal and repeat the version check.

## Find your practice files

We will record only the two files from Lesson 1.1.3. Return to the folder that contains them.

```console
$ cd ~/mrs-practice
(no output)
```

```console
$ pwd
/home/ada/mrs-practice
```

Check the **last folder name**. Stop here if you are in your home folder or in the course repository.

```console
$ ls -1
plots
readings
report.sh
```

A **repository** is a project whose history Git manages. Ask Git to create one here. `init` means initialise, and `-b main` gives the first line of work the name `main`. Run this once in the new practice folder.

```console
$ git init -b main
Initialized empty Git repository in /home/ada/mrs-practice/.git/
```

`ls -a` includes normally hidden names beginning with a dot. Find `.git`. Git stores the project's records there. Leave the contents alone.

```console
$ ls -a
.  ..  .git  plots  readings  report.sh
```

## Choose which files to record

`status` describes work Git sees. `--short` prints one line per change. The two question marks mean **untracked**. Git sees a file but has never saved a version of it.

```console
$ git status --short
?? readings/
?? report.sh
```

The empty `plots` folder is missing from this list because Git records files. Use `add` to select the first file for your next snapshot. This selection is called the **staging area**.

```console
$ git add report.sh
(no output)
```

```console
$ git status --short
A  report.sh
?? readings/
```

`A` in the first column means “added to the next snapshot”. Select the reading too.

```console
$ git add readings/wheel.txt
(no output)
```

```console
$ git status --short
A  readings/wheel.txt
A  report.sh
```

## Save a snapshot

A saved snapshot is a **commit**. Git records an author name and email with it. Use your own details in place of the examples. These settings apply only to this practice repository. Choose an email you are comfortable sharing if you later publish any project.

```console
$ git config user.name "Ada Student"
(no output)
```

```console
$ git config user.email "ada@example.org"
(no output)
```

Write a message describing what this version does. The option `-m` introduces the message. The short identifier on your computer will differ.

```console
$ git commit -m "Report the left wheel reading"
[main (root-commit) 6cb419a] Report the left wheel reading
 2 files changed, 4 insertions(+)
 create mode 100644 readings/wheel.txt
 create mode 100644 report.sh
```

Ask what remains to be saved.

```console
$ git status --short
(no output)
```

## Look at a change before saving it

In VS Code change `readings/wheel.txt` from `1024` to `2048`. Save the file. `diff` compares your working file to the staged version. `--no-pager` keeps this small result in the same window. The lines starting with a minus and a plus show the old and new values.

```console
$ git --no-pager diff
…
-1024
+2048
```

Select the new version.

```console
$ git add readings/wheel.txt
(no output)
```

Try the comparison again. Why is it quiet now?

```console
$ git --no-pager diff
(no output)
```

The working file matches the staged copy. To compare the staged copy with the last **commit**, add `--cached`.

```console
$ git --no-pager diff --cached
…
-1024
+2048
```

```console
$ git commit -m "Record half a wheel turn"
[main 3d85a2e] Record half a wheel turn
 1 file changed, 1 insertion(+), 1 deletion(-)
```

`log` shows history, `--oneline` gives each commit one line and `-2` asks for the last two. Newest comes first.

```console
$ git --no-pager log --oneline -2
3d85a2e Record half a wheel turn
6cb419a Report the left wheel reading
```

**Checkpoint.** Explain the three separate actions you took to save a file in the editor, select that version with `git add` and record it with `git commit`. Which of them sent your file to the internet?

[Pro Git · Recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) explains these three states with diagrams.

---

[Module contents](README.md) · [Course overview](../../README.md)
