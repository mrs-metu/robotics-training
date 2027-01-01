# 1.2.3 · Make Bash and Python files executable

You have used a program by typing its name. Now you will find where that program lives and make one of your own files run the same way. Use an **Ubuntu** terminal, including on the Docker route.

## Find a program

`command -v` asks Bash where it found a command.

```console
$ command -v git
/usr/bin/git
```

`/usr/bin/git` is a file the operating system can run. That makes it an **executable**. Bash looks for program names in the folders listed in the variable `PATH`. Each colon separates two folders. The order and extra entries vary.

```console
$ echo "$PATH"
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:…
```

Some commands are part of Bash itself. Check a familiar one.

```console
$ type -t cd
builtin
```

| Ubuntu path | What to expect there |
|---|---|
| `/` | Top of the filesystem |
| `/home` | Users' personal folders |
| `/etc` | System settings, including the release information in `/etc/os-release` |
| `/usr/bin` | Installed commands such as Git |
| `/usr/lib` | Libraries, or reusable code other programs can load |
| `/usr/include` | Header files that describe how C and C++ programs can use installed code |
| `/opt/ros/jazzy` | ROS 2 files after the installation lesson |

You can inspect system folders. Keep your own files in your home directory.

## Make a new Linux practice folder

The first practice folder may be on a Windows or macOS host. Do this exercise inside Ubuntu's home folder so Linux file permissions work consistently. Use a different folder name if one of your own projects already uses this name.

```console
$ mkdir ~/mrs-scripts
(no output)
```

```console
$ cd ~/mrs-scripts
(no output)
```

```console
$ pwd
/home/ada/mrs-scripts
```

In VS Code choose **File → New Text File**, then **Save As**. Enter the full path shown by `pwd` followed by `/wheel.sh`. If you are inside the container, save inside its Linux home. Enter these two lines in the editor and save.

```bash
#!/usr/bin/env bash
echo "Wheel ready"
```

The first line is special. `#!` at the very start of a file is called a **shebang**. When you run the file directly, it tells Linux which program should interpret the text. Here `/usr/bin/env` finds `bash` using `PATH`. Keep this line first with no blank line above it.

## Give the owner permission to run the file

First, explicitly tell Bash to read the file.

```console
$ bash wheel.sh
Wheel ready
```

Now try running the file directly. `./` means “in my current folder”. A newly created plain text file usually gives this result.

```console
$ ./wheel.sh
bash: ./wheel.sh: Permission denied
```

`ls -l` gives a longer description. Read the first group of characters. The date, file size, user and group can differ.

```console
$ ls -l wheel.sh
-rw-r--r-- 1 ada ada 39 Jan 1 10:30 wheel.sh
```

Ignore the first dash for now. The next three characters are the owner's permissions. `r` allows reading, `w` allows writing and `x` allows execution. There is a dash where `x` could be. The command `chmod` changes permissions. `u+x` adds the execute permission for the file's owner.

```console
$ chmod u+x wheel.sh
(no output)
```

```console
$ ls -l wheel.sh
-rwxr--r-- 1 ada ada 39 Jan 1 10:30 wheel.sh
```

```console
$ ./wheel.sh
Wheel ready
```

Why keep the `./`? The current folder usually does not appear on `PATH`. A bare `wheel.sh` would ask Bash to search its program folders.

## Repeat with Python

Find the Python interpreter, the program that reads Python code.

```console
$ command -v python3
/usr/bin/python3
```

If no path appears, refresh the Ubuntu software list as in Lesson 1.2, then install the interpreter. Skip this installation if you already have it.

```console
$ sudo apt install python3
…
Setting up python3 …
```

Create `wheel.py` beside `wheel.sh`. The shebang now selects Python. The second line is a comment. The last line asks Python to print a message.

```python
#!/usr/bin/env python3
# The number is a sensor reading.
print("Wheel counts", 512)
```

```console
$ python3 wheel.py
Wheel counts 512
```

```console
$ chmod u+x wheel.py
(no output)
```

```console
$ ./wheel.py
Wheel counts 512
```

**Experiment.** Change 512 to 1024 and save. Run the file both ways. If the direct command mentions `python3\r` or a bad interpreter, select **LF** in the editor's line-ending menu, save and try again.

**Checkpoint.** Explain why you used `source` for a Bash function, `python3` to read a Python file and `./` to run a local executable. The Git shortcuts you created are functions, so they need no `chmod`.

---

[Module contents](README.md) · [Course overview](../../README.md)
