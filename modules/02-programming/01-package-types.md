# 2.1 · Your first wheel reading in Python

Imagine putting a dot on a wheel. Start with the dot at the top. When it passes the right edge after a clockwise quarter turn, a sensor reports **1,024 ticks**. What should the computer display?

A rotary **encoder** is a sensor that measures rotation. In our example it counts 4,096 equal increments, or ticks, per full turn. We call that number the **resolution**. For this exercise we chose clockwise as the positive direction. Turning back gives a negative change in ticks.

Divide 1,024 by 4,096 on paper. You should get 0.25 turns. Now you have a way to check your program.

## Create a place for your own files

Open a fresh Ubuntu terminal. Go to the course folder.

```console
$ cd ~/git/robotics-training
(no output)
```

Check where you landed. The examples use `ada` as a Linux username. You may see a different name or a path inside a container.

```console
$ pwd
/home/ada/git/robotics-training
```

Check the branch you selected in Module 1. Your own ID should appear after `exercise/`. If the answer is `main`, return to the [branch exercise](../01-environment/02a-clone-the-course.md) and switch to your own branch before editing any files.

```console
$ git branch --show-current
exercise/ada
```

Create a folder for your work. The `-p` option also creates the parent folder `exercises` if it is missing. Your files here will remain separate from the supplied examples.

```console
$ mkdir -p exercises/encoder
(no output)
```

Move into the new folder and verify its location.

```console
$ cd exercises/encoder
(no output)
```

```console
$ pwd
/home/ada/git/robotics-training/exercises/encoder
```

## Save three lines of Python

In VS Code, open the `robotics-training` folder using **File → Open Folder**. Click **Explorer** on the left, expand `exercises` and select `encoder`. Click the **New File** icon and name the file `wheel.py`. If you reopened VS Code, check your terminal location again. The editor and terminal can be looking at different folders.

Type these lines **into the file**. Press Ctrl+S to save. If a file with this name already exists, inspect your previous work before changing it.

```python
ticks = 1024             # how far the wheel moved
counts_per_turn = 4096   # how many ticks make one turn
print(ticks / counts_per_turn, "turns")
```

The first two lines give names to numbers. A name like `ticks` is a **variable**. The equals sign assigns the value on its right to the name on its left. Python ignores the comment after `#`. On the last line, `/` divides the numbers and `print` writes the result and the quoted label to the terminal.

Back in the terminal, check that the file exists in this folder.

```console
$ ls wheel.py
wheel.py
```

Ask Python to read and run the saved file. Python is the **interpreter**, the program that carries out these instructions.

```console
$ python3 wheel.py
0.25 turns
```

If you see `can't open file`, compare the folder in the error message with the location of `wheel.py` in Explorer. Check the spelling and the `.py` ending. If you get no output at all, check that the file has been saved.

## Change the direction

Change only `1024` to `-1024` in the first line. Save again. Which part of the output should change?

```console
$ python3 wheel.py
-0.25 turns
```

Now change it back to `1024`. Engineers often express angles in **radians**. One turn is 2π radians, or about 6.283185. A quarter turn should be about 1.57 radians. Replace the last line with these three lines.

```python
turns = ticks / counts_per_turn
angle = turns * 6.283185307179586
print(round(angle, 4), "rad")
```

The asterisk multiplies. `round(angle, 4)` rounds the value for display to four decimal places. The variable `angle` still holds the original result.

```console
$ python3 wheel.py
1.5708 rad
```

**Try it without a hint.** Change the resolution to 2,048. Predict the answers for −512 ticks and 2,048 ticks. Run each case separately and record both predictions and observations. Why would changing the resolution matter if the wheel reported the same tick count? Restore the original values before moving on.

**Checkpoint.** Close the terminal. Reopen it, find `wheel.py` and produce a different angle. Show which line changes the units.

---

[Module contents](README.md) · [Course overview](../../README.md)
