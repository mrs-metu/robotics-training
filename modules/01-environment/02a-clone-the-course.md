# 1.2a · Make a home for your projects and clone the course

You have saved two versions of your own files. The lab has already recorded many versions of a different project on GitHub. A **clone** is a local copy of that project with its history. You will make one clone and choose your own line of work inside it.

## Why use a folder called ~/git?

When you join a lab you may work on several projects. If they all sit directly inside one folder, you can find them quickly and check them together. We chose `~/git` for that folder. Git itself works in other locations too. Our short Bash commands will look one level inside `~/git`.

| Location on Ada's Ubuntu computer | What belongs there |
|---|---|
| `/home/ada` or `~` | Ada's home, including Documents and the practice folder |
| `~/git` | One ordinary folder that groups projects |
| `~/git/robotics-training` | The course files and their own Git history |
| `~/git/robotics-training/.git` | The hidden history and settings Git manages for this course |
| `~/ros_ws` | A separate place for the ROS build tools later |

The names `git` and `.git` look similar. We create `git` ourselves. Git creates `.git` inside each repository. **Do not run `git init` in the parent folder.** The practice repository from the previous lesson can stay where it is.

## Create the parent folder

Use the same Bash terminal as before. On the Docker route this is still your host terminal. First leave `mrs-practice` and go home.

```console
$ cd ~
(no output)
```

Make the parent folder. The `-p` option also accepts an existing folder, so you can repeat this step.

```console
$ mkdir -p git
(no output)
```

```console
$ cd git
(no output)
```

```console
$ pwd
/home/ada/git
```

```console
$ ls -1
(no output)
```

An empty listing is normal on your first visit. If you see `robotics-training` already, skip the clone command and inspect it below. Leave other projects alone.

## Download the course once

Open [the course repository](https://github.com/mrs-metu/robotics-training) in a browser. Under **Code → HTTPS** find its address. Compare the owner `mrs-metu` and the project name `robotics-training` with the example. The following command downloads the files and history. It works without signing in to this public repository.

```console
$ git clone https://github.com/mrs-metu/robotics-training.git
Cloning into 'robotics-training'...
…
Receiving objects: 100% …, done.
…
```

Wait for the prompt to return. Git creates a folder but leaves your terminal in its parent. Check the result.

```console
$ ls -1
robotics-training
```

If Git says the destination already exists, do not delete it. Inspect the folder before going further. A ZIP extraction has no Git history. If that is what you have, preserve your work in a separate folder and make a fresh clone in the name used here.

Enter the copy. Try `cd rob` and **Tab**.

```console
$ cd robotics-training
(no output)
```

A **remote** is an address Git remembers for exchanging commits. `origin` is the default nickname for the source of your clone.

```console
$ git remote get-url origin
https://github.com/mrs-metu/robotics-training.git
```

If the command reports “not a git repository”, check `pwd` and look for the hidden `.git` directory. If the owner or project is different, stop before editing.

## Open the same files in VS Code

Choose **File → Open Folder** and open `git/robotics-training` under your home. Find `README.md`, `modules`, `examples`, `robots` and `tools` in the Explorer. The editor and terminal now point to the same files.

**Native Ubuntu** users can open **Terminal → New Terminal** in VS Code and continue at **Give your work a branch**.

### Docker users only · Cross into Ubuntu

The host stores your clone. VS Code will share that folder with a container, so editing from either side changes the same files. Review the [container settings](../../.devcontainer/devcontainer.json) from the course. They select an Ubuntu 24.04 image, a Linux account called `vscode`, an optional graphical desktop and a shortcut to the course.

1. Make sure Docker is running. With the clone open in VS Code, press **F1** and choose **Dev Containers: Reopen in Container**. Wait for the build to finish.
2. Confirm that the lower left shows a Dev Container. Open **Terminal → New Terminal** in this window. Use this Ubuntu terminal for all further lessons.
3. For graphical applications, open **Ports**, follow the local address for port **6080**, select **Connect** and use the [Desktop Lite](https://github.com/devcontainers/features/blob/main/src/desktop-lite/README.md) default password `vscode`. Keep the forwarded port private and local.

Check which user is running inside Ubuntu.

```console
$ whoami
vscode
```

Check the automatically created link. `readlink` shows the path a link points to. The exact number of parent steps depends on the mount location.

```console
$ readlink ~/git/robotics-training
../../../workspaces/robotics-training
```

If the link is missing, reopen the correct root folder with the supplied configuration and check the creation log. Avoid making a second clone. Save project files in the mounted folder. Your host practice files, installed programs and Linux home settings are separate. After a container rebuild you may need to repeat setup.

## Give your work a branch

From here on everyone uses **Ubuntu Bash**. Each new VS Code terminal can start in a different folder. Go to the course and check the address.

```console
$ cd ~/git/robotics-training
(no output)
```

```console
$ pwd
/home/ada/git/robotics-training
```

Docker users may see `/home/vscode/git/robotics-training` or the mounted path `/workspaces/robotics-training`. Locate the three working areas.

```console
$ ls -d modules examples robots
examples  modules  robots
```

A **branch** names a line of work. At first your branch and the lab's `main` can point to the same snapshot. Later your commits can move your branch forward while `main` stays at the lab version.

```console
$ git status --short --branch
## main...origin/main
```

A fresh clone shows only this line. The two names mean your local `main` follows the copy of `main` Git last saw on the server. If you see additional lines, inspect your existing work before switching branches.

**Once per student.** Replace `ada` with your short ID, using letters and numbers without spaces. The `-c` requests a new branch. The final `main` selects its starting snapshot. `--no-track` keeps it independent of the lab's remote branch.

```console
$ git switch --no-track -c exercise/ada main
Switched to a new branch 'exercise/ada'
```

```console
$ git branch --show-current
exercise/ada
```

**On a later visit**, if your branch already exists and you are on a different clean branch, switch back without `-c`. If you are already on your exercise branch, skip this example.

```console
$ git switch exercise/ada
Switched to branch 'exercise/ada'
```

**Checkpoint.** Close the terminal, reopen it and find your course folder again. Prove you are on your exercise branch and explain why the course files have not visibly changed. The next lesson teaches [short Bash commands for your projects](02b-github-and-copilot.md).

[Git clone](https://git-scm.com/docs/git-clone) · [Git switch](https://git-scm.com/docs/git-switch) · [VS Code development containers](https://code.visualstudio.com/docs/devcontainers/containers)

---

[Module contents](README.md) · [Course overview](../../README.md)
