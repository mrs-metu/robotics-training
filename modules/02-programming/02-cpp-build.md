# 2.2 · Compile and link a C++ library

In [Lesson 2.1a](01a-first-cpp.md) one file contained every instruction. The lab example separates the calculation from the program that displays the answer. Find the calculation before you build it.

## Read one call across three files

Open a fresh Ubuntu terminal. Save the course location in a short variable for this terminal.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Go to the supplied C++ example.

```console
$ cd "$LAB/examples/programming/cpp"
(no output)
```

List one filename per line. The option is a digit one. Your system may sort capital letters differently.

```console
$ ls -1
CMakeLists.txt
check_encoder.cpp
encoder.cpp
encoder.hpp
log_angles.cpp
main.cpp
```

Start at [main.cpp](../../examples/programming/cpp/main.cpp). The file is short enough to read in the terminal.

```console
$ cat main.cpp
#include "encoder.hpp"
#include <iostream>
double read(const Encoder& encoder, int ticks) {
    return encoder.radians(ticks);
}
int main() {
    Encoder encoder;
    std::cout << read(encoder, 1024) << " rad\n";
}
```

First find `main`. It creates an `Encoder` using the default resolution. It calls `read` with that object and 1,024 ticks. The `read` function passes the measurement to `encoder.radians`. The `const Encoder&` spelling lets the function read the caller's encoder. You will test that in [Lesson 2.4](04-objects-and-threads.md).

Open [encoder.hpp](../../examples/programming/cpp/encoder.hpp). A **header** tells the compiler what names and operations exist. Find `double radians(int ticks) const;`. This line promises an operation taking an integer and returning a decimal value. The trailing `const` promises that asking for an angle leaves the encoder unchanged.

Open [encoder.cpp](../../examples/programming/cpp/encoder.cpp). Locate `Encoder::radians`. The `::` tells you which class the operation belongs to. Find the multiplication and division. Which file would you change to report a different reading? Which one would you inspect if the formula were wrong?

## Make the first executable directly

Keep the generated files separate from the supplied code. Save the output path in a variable called `out`.

```console
$ out="$LAB/runs/programming"
(no output)
```

Create the directory and its parents if necessary.

```console
$ mkdir -p "$out"
(no output)
```

Pass both source files to `g++`. The compiler translates each source file. A **linker** then joins the translated pieces, matching the call to `radians` with its definition. The `-Wall` and `-Wextra` options request useful warnings.

```console
$ g++ -std=c++17 -Wall -Wextra main.cpp encoder.cpp -o "$out/direct"
(no output)
```

Run the result. Predict the angle first.

```console
$ "$out/direct"
1.5708 rad
```

## Let CMake remember the file list

Open [CMakeLists.txt](../../examples/programming/cpp/CMakeLists.txt). A **target** is something the project asks the build tools to make. Locate the following three instructions in the file.

| Instruction in the file | What it asks for |
|---|---|
| `add_library(encoder SHARED encoder.cpp)` | Build the calculation in a separate file called `libencoder.so`. |
| `add_executable(read_encoder main.cpp)` | Make a runnable program named `read_encoder`. |
| `target_link_libraries(read_encoder PRIVATE encoder)` | Connect that program to the encoder library. |

**Configure.** CMake reads the instructions and prepares a build directory. `-S .` tells it to read sources from the current folder. `-B` gives the destination for its build files. The selected lines below are from the end of a typical run. Timings and paths can vary.

```console
$ cmake -S . -B "$out/build"
…
-- Configuring done (0.6s)
-- Generating done (0.0s)
-- Build files have been written to: /home/ada/git/robotics-training/runs/programming/build
```

**Build.** Ask CMake to run the build tools it prepared. Look for these lines among the progress messages. The extra targets provide a test and a two-wheel logger.

```console
$ cmake --build "$out/build"
…
[ 25%] Built target encoder
…
[ 50%] Built target read_encoder
…
[ 75%] Built target check_encoder
…
[100%] Built target log_angles
```

**Run.** Compare the new program with the one you built directly.

```console
$ "$out/build/read_encoder"
1.5708 rad
```

## Check more than one answer

A **test** compares an observed result with a value you expect. Read [check_encoder.cpp](../../examples/programming/cpp/check_encoder.cpp). Find the negative tick count, then the line that changes only the left encoder.

```console
$ "$out/build/check_encoder"
Angle, calibration and input checks passed.
```

`ctest` runs the tests listed by CMake. Its summary counts test programs. The single program here checks several cases. Look for the summary line.

```console
$ ctest --test-dir "$out/build" --output-on-failure
…
100% tests passed, 0 tests failed out of 1
```

Some releases print `100% tests passed out of 1`. If a test fails, read the first reported mismatch before changing the expected number.

**Checkpoint.** In VS Code, change `1024` in `main.cpp` to `-1024`. Save. Run the old build once, rebuild with the CMake build command, then run it again. Restore the original line and rebuild. Can you explain why only one of the two executables changed?

---

[Module contents](README.md) · [Course overview](../../README.md)
