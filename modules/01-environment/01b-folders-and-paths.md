# 1.1.2 · Find your way around folders

Create a folder for a robot experiment. Your goal is to find it again in a new terminal even if you start somewhere else. Use the same Bash window until the last exercise.

## Start from home

`cd` means **change directory**. The word after a command is called an **argument**. Here it tells Bash the destination. A tilde, `~`, stands for your own home folder.

```console
$ cd ~
(no output)
```

When a command succeeds quietly, the next prompt appears immediately. The words “no output” are our note to you. Check what changed.

```console
$ pwd
/home/ada
```

`ls` lists the names in the current folder. Your home may contain other names or no visible entries at all.

```console
$ ls
Desktop  Documents  Downloads  Pictures
```

## Create a folder without moving into it

`mkdir` means **make directory**. Use a new folder for this exercise. If `mrs-practice` already contains your own work, substitute a different name like `mrs-practice-2` in the practice lessons.

```console
$ mkdir mrs-practice
(no output)
```

Predict what `pwd` will print. Did making the folder move you?

```console
$ pwd
/home/ada
```

Look for the new name. You can also open your home in the graphical file manager and find the same folder there.

```console
$ ls
Desktop  Documents  Downloads  mrs-practice  Pictures
```

Now move inside it. Try typing `cd mrs-p` and pressing **Tab**. Bash completes a unique folder name. A final slash is fine. Press Enter to run the completed line.

```console
$ cd mrs-practice
(no output)
```

```console
$ pwd
/home/ada/mrs-practice
```

## Make two folders inside it

Your car will need a place for measurements and another for plots. Create them separately.

```console
$ mkdir readings
(no output)
```

```console
$ mkdir plots
(no output)
```

An **option** changes how a command behaves. In `ls -1` the character after the dash is the number one. It asks for one name per line.

```console
$ ls -1
plots
readings
```

A **relative path** starts at your current folder. After `cd `, type `rea` and press Tab.

```console
$ cd readings
(no output)
```

```console
$ pwd
/home/ada/mrs-practice/readings
```

## Read a path one part at a time

The first slash in `/home/ada/mrs-practice/readings` means the top of the filesystem, called the **root**. Each later slash separates two names. A path starting at the root is **absolute**. On a different computer, the first part of the address may differ.

| Path while inside `readings` | Destination |
|---|---|
| `.` | The folder you are in, `readings` |
| `..` | Its parent, `mrs-practice` |
| `../plots` | Up to the parent and down into `plots` |
| `~/mrs-practice/plots` | Start from home and enter `mrs-practice`, then `plots` |
| `/home/ada/mrs-practice/plots` | The absolute path on Ada's Ubuntu machine |

<!-- practice-folders -->

Try the wrong route first. Bash looks for a folder called `plots` **inside** `readings`.

```console
$ cd plots
bash: cd: plots: No such file or directory
```

A failed `cd` leaves you where you were. This time go through the parent.

```console
$ cd ../plots
(no output)
```

```console
$ pwd
/home/ada/mrs-practice/plots
```

## Work in two views

Keep the first terminal in `plots`. On Ubuntu open another tab with **Ctrl+Shift+T**. In VS Code, choose **Terminal → New Terminal**, then use the split terminal icon. In Git Bash or macOS Terminal you can also open a second window. Start Bash there if you did so in Lesson 1.1.1.

In the **second** view, go straight to the other folder. The home-relative path works even when a new terminal starts somewhere unexpected.

<!-- terminal-start: ~ -->

```console
$ cd ~/mrs-practice/readings
(no output)
```

```console
$ pwd
/home/ada/mrs-practice/readings
```

Return to the **first** view and check its location.

<!-- terminal-start: ~/mrs-practice/plots -->

```console
$ pwd
/home/ada/mrs-practice/plots
```

Each shell has its own current folder. They share the files on disk. Later one window will run a simulator while another sends a command.

## Switch between two working folders

In the first terminal you are in `plots`. Move up one level.

```console
$ cd ..
(no output)
```

Before listing the files, name the two folders you expect to see.

```console
$ ls
plots  readings
```

Type `cd rea`, press **Tab** to finish the folder name, then press **Enter**. If the terminal adds a trailing slash, leave it there.

```console
$ cd readings
(no output)
```

Use a single dash to return to the folder you just left. This time Bash prints the destination.

```console
$ cd -
/home/ada/mrs-practice
```

**Your turn.** Use your second terminal. Find `plots`, move to `readings` without going home, and switch back with `cd -`. Use `pwd` only when you need to check where you landed. Later lessons give a starting folder and assume you can reach it. Leave the folders in place.

---

[Module contents](README.md) · [Course overview](../../README.md)
