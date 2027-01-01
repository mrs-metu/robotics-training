# 2.1.1 · Build the same reading in C++

You have one Python script that prints a wheel angle. Write the same calculation in C++ and see what happens when you change the reading in both files. A **compiler** translates your C++ text into machine code. You will run the resulting program from a separate file.

## Start in the folder from Lesson 2.1

Open a fresh Ubuntu terminal and enter your exercise directory.

```console
$ cd ~/git/robotics_tutorials/exercises/encoder
(no output)
```

Start the executable Python script you created in [2.1](01-package-types.md). If the answer differs, check your input values. If the script will only run with `python3 wheel.py`, check its first line and execute permission.

```console
$ ./wheel.py
1.5708 rad
```

Create `wheel.cpp` beside `wheel.py` in VS Code. Compare your Python calculation with the C++ program. Enter only the C++ version in the new file.

```python
#!/usr/bin/env python3
ticks = 1024
counts_per_turn = 4096
turns = ticks / counts_per_turn
angle = turns * 6.283185307179586
print(round(angle, 4), "rad")
```

```cpp
#include <iostream>

int main() {
    int ticks = 1024;  // measurement
    int counts_per_turn = 4096;
    double angle = 6.283185307179586
                   * ticks / counts_per_turn;
    std::cout << angle << " rad\n";
    return 0;
}
```

Read the file from the top.

- `#include <iostream>` gives the program access to the C++ output tools. In C++, a comment on a line starts with `//`.
- `main` is where the program starts. The two braces enclose the instructions. Most instructions here end in a semicolon.
- `int` stores an integer. `double` stores a number that can include a fractional part. Starting the calculation with a decimal number keeps the fractional part of the division.
- `std::cout` writes to the terminal. Each `<<` sends the next value to that output. The `\n` inside the quoted text starts a new line.
- `return 0` reports success to the shell.

## Compile the C++ program

Make a directory to hold the generated program. Git ignores folders named `build` in this course.

```console
$ mkdir -p build
(no output)
```

Read the command before typing it. `g++` is the C++ compiler driver. `-std=c++17` selects the language version. `wheel.cpp` is your source file. `-o` tells the compiler driver where to put the finished program. We call the output `wheel`.

```console
$ g++ -std=c++17 wheel.cpp -o build/wheel
(no output)
```

Check for the new file. If the build printed an error, look at the **first** file name and line number it mentions. Fix that line, save and build again before running anything.

```console
$ ls build
wheel
```

Run the executable you just built.

```console
$ ./build/wheel
1.5708 rad
```

## Edit both sources and predict both answers

Change `1024` to `2048` in **both** `wheel.py` and `wheel.cpp`. Save both files. Half a turn is π radians. Which program will show the new angle immediately?

Run your Python script. The interpreter reads your saved change each time you start it.

```console
$ ./wheel.py
3.1416 rad
```

Run the C++ executable again, without recompiling yet.

```console
$ ./build/wheel
1.5708 rad
```

The old executable still contains 1,024. Saving `wheel.cpp` changed the source file. The file `build/wheel` still holds the earlier machine code. Use the Up arrow to find the compiler command again. Read the input and output filenames before pressing Enter.

```console
$ g++ -std=c++17 wheel.cpp -o build/wheel
(no output)
```

Run the newly built program.

```console
$ ./build/wheel
3.14159 rad
```

Both results now describe half a turn. Python shows four decimal places because of `round(angle, 4)`. C++ uses its default display precision here.

| After editing | What to do before running | Command to run |
|---|---|---|
| `wheel.py` | Save the script. Its execute permission stays set. | `./wheel.py` |
| `wheel.cpp` | Save the source and recompile it with `g++`. | `./build/wheel` |

## Find a mistake that compiles

Replace the two-line angle calculation with `double angle = (ticks / counts_per_turn) * 6.283185307179586;`. Predict, rebuild, then run. Both values in parentheses are integers. C++ evaluates `2048 / 4096` as the integer zero. Multiplying that zero by a decimal still gives zero. Restore the original calculation and confirm the half turn again.

## Save the two programs with Git

Stay inside `exercises/encoder`. Use the command you learned in Module 1. The option `--branch` adds the name of the branch. The option `--untracked-files=all` lists individual files inside new folders. The two question marks identify files Git has never recorded.

```console
$ git status --short --branch --untracked-files=all
## exercise/ada
?? wheel.cpp
?? wheel.py
```

Where is `build/wheel`? The [ignore file](../../.gitignore) tells Git to leave folders called `build` out of this listing. Another student can recreate the executable from the source.

Use your own exercise branch. If you see `main` or unexpected changes, return to [the branch lesson](../01-environment/02a-clone-the-course.md) before continuing. Select just the two source files.

```console
$ git add wheel.cpp wheel.py
(no output)
```

Check your selection. The letter `A` means the file will be added.

```console
$ git status --short
A  wheel.cpp
A  wheel.py
```

If these are the only staged files and you have checked the answers, record the programs.

```console
$ git commit -m "Convert wheel counts to radians in Python and C++"
[exercise/ada …] Convert wheel counts to radians in Python and C++
 2 files changed, … insertions(+)
 create mode 100644 exercises/encoder/wheel.cpp
 create mode 100755 exercises/encoder/wheel.py
```

On Linux, Git normally records `100755` for an executable script and `100644` for ordinary source text. Some shared folders report the same mode for both files. Use `ls -l` to check the local permissions.

Repeat this habit as you add programs. Before each commit, explain what you changed and how you checked the result.

**Checkpoint.** Show which file you edit and which file you run in each language. Why would giving `wheel.cpp` execute permission still leave `build/wheel` unchanged? Explain how a successful compilation can still produce the wrong angle.

---

[Module contents](README.md) · [Course overview](../../README.md)
