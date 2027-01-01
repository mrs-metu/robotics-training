# 1.1.3 · Write a file and run your first Bash script

Imagine a wheel sensor has reported 512 counts. You want to save that reading and have the terminal tell you which experiment it belongs to. Keep the same two terminal windows open.

## Write one line in a file

In VS Code choose **File → Open Folder** and select the `mrs-practice` folder you made inside your home. The **Explorer** panel on the left shows `plots` and `readings`. Right-click `readings`, select **New File**, name it `wheel.txt` and press Enter.

Click inside the new file. Turn off **File → Auto Save** for this exercise if it is enabled. Type the following line **in the editor** and save with **Ctrl+S** or **Command+S** on a Mac.

```text
512
```

Press Enter at the end of the line and save again so your terminal starts the next prompt on a new line. A file is a named piece of data. The ending `.txt` tells people and editors to expect plain text. Bash can read it from another window.

```console
$ cd ~/mrs-practice
(no output)
```

```console
$ ls readings
wheel.txt
```

`cat` prints the contents of a text file. It takes a path, so you can read a file in another folder without moving.

```console
$ cat readings/wheel.txt
512
```

Replace `512` with `1024` in the editor. Before saving, repeat the last command with **↑** and **Enter**. Why does the terminal still show 512? Save the file and check again.

```console
$ cat readings/wheel.txt
1024
```

## Give the experiment a name

A **script** is a file containing instructions. Create `report.sh` directly inside `mrs-practice`, alongside the two folders. On Windows, click **CRLF** in the VS Code status bar if you see it and select **LF**. This makes the lines end the way Bash expects. Save these lines in `report.sh`.

```bash
# Report one reading from the wheel sensor.
echo "Wheel counts"
cat readings/wheel.txt
```

The first line is a **comment**. Bash ignores the words after the `#` here. The comment explains the file to its reader. The next two lines are commands you already know. The quotation marks keep the words together.

First **read** the script. Confirm all three lines appear.

```console
$ cat report.sh
# Report one reading from the wheel sensor.
echo "Wheel counts"
cat readings/wheel.txt
```

Now **run** it. The command `bash` starts another Bash process that reads the file and carries out its instructions. Predict which lines will produce output.

```console
$ bash report.sh
Wheel counts
1024
```

Add a `#` and a space before `echo`, save and run the same command again.

```console
$ bash report.sh
1024
```

Remove that extra `#` and save. You have changed the program without changing the data.

## Find a broken relative path

Move into `readings` and run the script from there.

```console
$ cd readings
(no output)
```

```console
$ bash ../report.sh
Wheel counts
cat: readings/wheel.txt: No such file or directory
```

The heading proves Bash found the script. The message names the command that failed, `cat`, and the path it tried to open. Its current folder is already `readings`. There is no second `readings` inside it.

```console
$ cd ..
(no output)
```

```console
$ bash report.sh
Wheel counts
1024
```

**Try without the example.** Change the heading to say “Left wheel counts”. Confirm the number stays the same. Save this version for the first Git exercise.

**Next.** If you chose native Ubuntu, continue to [Lesson 1.2](02-terminal-and-git.md). Docker users prepare the host in [Lesson 1.1.4](01d-docker-host.md) first.

---

[Module contents](README.md) · [Course overview](../../README.md)
