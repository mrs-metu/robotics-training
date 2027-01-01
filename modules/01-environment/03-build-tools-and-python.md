# 1.3 · Set up the compiler, editor and Python environments

How can two terminals on the same machine find different copies of Python? You will make this happen, check the location of each copy and switch back. First install the tools that the next module uses.

Use Ubuntu Bash throughout. If you chose Docker, open a terminal **inside the course container**. A Windows PowerShell or macOS prompt will not run Ubuntu package commands.

## 1 · Find the course

Give the course folder a short name in this shell. `export` makes the name available to programs you start here. The example student is Ada. Your username will replace `ada`. Docker normally uses `vscode`.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Move into the folder. The quotation marks keep the path together even if part of it contains a space.

```console
$ cd "$LAB"
(no output)
```

Check the current directory before creating anything.

```console
$ pwd
/home/ada/git/robotics-training
```

Look for the file that lists the Python packages for this project.

```console
$ ls requirements.txt
requirements.txt
```

If you get `No such file or directory`, locate the folder containing the course README and the `modules` folder. Running these steps in a different directory creates an environment that the course tools cannot find.

## 2 · Install tools with Ubuntu

A **package** is a unit of software Ubuntu can install and update. **APT** is Ubuntu's package manager. It keeps a local list of available packages. `sudo` runs the command that follows with administrator privileges. If prompted, enter your Ubuntu password and press Enter. The terminal hides the characters while you type.

Refresh the list. This can take a minute. Wait for the prompt to return. Long examples on this page show excerpts, with `…` marking lines left out. Your version numbers and counts may differ.

```console
$ sudo apt update
…
Reading package lists... Done
…
```

If Ubuntu reports failed downloads, resolve them before installing. On a minimal Ubuntu image, check that the [Universe software source](04-ros-package-source.md) is enabled if APT cannot find a package.

A C++ compiler translates source files into machine code. `build-essential` includes the `g++` compiler. CMake describes how to build a project, `gdb` helps you inspect a running program and `pkg-config` finds installed libraries.

```console
$ sudo apt install build-essential cmake gdb pkg-config
…
Do you want to continue? [Y/n]
```

**Pause at the question.** Read the proposed changes. If they match the request and there is enough space, enter `y` and press Enter. Wait for a new prompt. Use `n` to cancel if the proposal includes unexpected removals. An up-to-date system may skip the question. Apply the same check to each installation below.

Ask Bash which compiler it will start. A path means it found an executable.

```console
$ command -v g++
/usr/bin/g++
```

Check the version. The first line is enough. We select the C++17 language standard when compiling in Module 2. The compiler version and the language standard are different numbers.

```console
$ g++ --version
g++ (Ubuntu 13.2.0-23ubuntu4) 13.2.0
…
```

Check CMake too.

```console
$ cmake --version
cmake version 3.28.3
…
```

Install Python's development files, the tool for making isolated environments and the package installer `pip`.

```console
$ sudo apt install python3-dev python3-venv python3-pip
…
Setting up python3-venv (…)
…
```

Install the Ubuntu copies of NumPy for arrays, SciPy for numerical methods, Matplotlib for plots and PyYAML for configuration files. Our ROS 2 programs will use Ubuntu's Python.

```console
$ sudo apt install python3-numpy python3-scipy python3-matplotlib python3-yaml
…
Setting up python3-matplotlib (…)
…
```

The simulator also uses graphics libraries. GLFW creates windows. The `-dev` package includes the files needed when compiling a C++ program that uses GLFW.

```console
$ sudo apt install libgl1-mesa-dri mesa-utils libglfw3 libglfw3-dev libosmesa6
…
Setting up libglfw3-dev (…)
…
```

Confirm that the build tools can find GLFW.

```console
$ pkg-config --modversion glfw3
3.3.10
```

## 3 · Locate Ubuntu's Python

An **interpreter** reads and runs Python code. First look up the path Bash will use for `python3`. If you see a path ending in `.venv/bin/python3`, skip ahead to the deactivation step, then return here.

```console
$ command -v python3
/usr/bin/python3
```

You can also give the exact path to select the interpreter. Check for Python **3.12**. The last number may be different on your machine.

```console
$ /usr/bin/python3 --version
Python 3.12.3
```

The `-c` option runs the short piece of Python inside quotes. `import` asks Python to load a library. Success here is silent. If you see `ModuleNotFoundError`, read the missing name and check the corresponding Ubuntu package.

```console
$ /usr/bin/python3 -c "import numpy, scipy, matplotlib, yaml"
(no output)
```

Find the start of the `Location` line in the next report. Record the path for comparison.

```console
$ /usr/bin/python3 -m pip show numpy
Name: numpy
…
Location: /usr/lib/python3/dist-packages
…
```

## 4 · Create a project environment

A **virtual environment** gives this course its own set of Python packages. That lets you try a specific library version for one project without replacing the system packages used by ROS. You create the environment once and activate it in each terminal where you need it.

Make sure you are still in the course folder. `-m venv` runs Python's environment tool. The final word, `.venv`, names the folder it creates. The leading dot makes it hidden in a normal directory listing.

```console
$ /usr/bin/python3 -m venv .venv
(no output)
```

Find the file that will change this shell's search path.

```console
$ ls .venv/bin/activate
.venv/bin/activate
```

**Predict** which path `command -v python3` will print after the next step. Use `source` so the changes apply to the shell you are using.

```console
$ source .venv/bin/activate
(no output)
```

You may see `(.venv)` at the start of your prompt. Check the actual path even if the prompt looks unchanged.

```console
$ command -v python3
/home/ada/git/robotics-training/.venv/bin/python3
```

Docker may show the mounted path under `/workspaces/`. Look for the `.venv/bin/` part. If you still see `/usr/bin/python3`, stop before installing packages.

Open [requirements.txt](../../requirements.txt) in the editor. Lines starting with `#` are comments. `mujoco==3.3.7` requests exactly that release. The other entries include tools for building a Python package in Module 2.

```console
$ python -m pip install -r requirements.txt
…
Successfully installed … mujoco-3.3.7 …
```

Here `python -m pip` runs the installer belonging to this interpreter. `-r` tells it to read the list in the named file. On a repeat run, `Requirement already satisfied` is normal. If you see `externally-managed-environment`, check the active interpreter again. Keep `sudo` out of this step.

Find the new copy of NumPy. Compare the location with the one you recorded earlier.

```console
$ python -m pip show numpy
Name: numpy
…
Location: /home/ada/git/robotics-training/.venv/lib/python3.12/site-packages
…
```

Check that the four libraries load together. This MuJoCo installation also supplies the C++ headers and shared library for [the simulator](../04-robotics/02-reference-simulation.md).

```console
$ python -c "import numpy, scipy, matplotlib, mujoco"
(no output)
```

## 5 · Save a record and switch back

Make a folder for local results. Git ignores this project’s `runs/` directory.

```console
$ mkdir -p runs
(no output)
```

`pip freeze` prints the installed package versions. The `>` symbol sends that output to a file. It replaces the file's previous contents if you repeat the command.

```console
$ python -m pip freeze > runs/python-environment.txt
(no output)
```

Use `grep` to show only the line containing `mujoco`.

```console
$ grep mujoco runs/python-environment.txt
mujoco==3.3.7
```

Leave the environment. Its files remain on disk.

```console
$ deactivate
(no output)
```

Ask Bash about Python once more.

```console
$ command -v python3
/usr/bin/python3
```

## 6 · Match VS Code to the terminal

1. In VS Code, open the course folder. In **Extensions**, install or enable Microsoft's **C/C++**, **CMake Tools**, **Python** and **Python Debugger**. For Docker, check the extensions are enabled inside the container.
2. Press **F1**, choose **Python: Select Interpreter** and locate `.venv/bin/python`. Use it for standalone Python and plotting in Module 2.
3. For ROS work choose `/usr/bin/python3`. Open a fresh terminal and check the path. Changing the editor selection can affect new terminals while an existing one keeps its previous environment.

**Try it without the instructions.** Open two terminals in the course folder. Activate the project environment in only one. Show the two interpreter paths, then explain why the same program might load a different library in the second shell.

---

[Module contents](README.md) · [Course overview](../../README.md)
