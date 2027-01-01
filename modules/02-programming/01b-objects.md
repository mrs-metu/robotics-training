# 2.1.2 · Write the same encoder class in Python and C++

Two wheels both report 1,024 ticks. The left encoder gives 2,048 ticks per turn, the right 4,096. How far did **each** wheel turn? Sketch your prediction before running either program.

## From a calculation to a function

Look at the two functions below. They compute the same angle. A **function** names a calculation, takes inputs and sends back a result with `return`. Read these as excerpts. You will run complete programs below.

```python
def radians(ticks, counts):
    return 6.283185307179586 * ticks / counts
```

```cpp
double radians(int ticks, int counts) {
    return 6.283185307179586 * ticks / counts;
}
```

Python uses indentation to show which lines belong to the function. C++ uses braces and declares the types of the inputs (`int`) and the returned value (`double`).

In both languages, a call to `radians(1024, 2048)` uses 1,024 as the measurement and 2,048 as the calibration. The right wheel needs `radians(1024, 4096)`. How could you avoid supplying the calibration every time a wheel reports a measurement?

## Give each wheel its own object

A **class** defines what an encoder can remember and do. An **object** is one particular encoder created from that definition. The objects `left` and `right` share a calculation, but each keeps its own resolution.

Open the two files from your clone. The programs are ready to run. Read the last few lines first and find the two objects.

[Python · encoder.py](../../examples/programming/oop/encoder.py) · [C++ · encoder.cpp](../../examples/programming/oop/encoder.cpp)

<!-- compare: examples/programming/oop/encoder.py | examples/programming/oop/encoder.cpp -->

Trace **one measurement** through both files.

1. **Create.** `left = Encoder(2048)` in Python and `Encoder left(2048);` in C++ create the left object. Python runs the initializer `__init__`. C++ runs the constructor `Encoder(int counts)`. Both call `set_resolution`.
2. **Store.** A function belonging to an object is a **method**. The setter method checks that the supplied number is positive, then saves it inside the object. Python's `self` is the object receiving the call. C++ knows which object to use when it reads `counts_` inside a method.
3. **Read.** The getter `left.resolution()` returns the stored value. The `const` after a C++ method promises that calling it leaves the object's ordinary fields unchanged.
4. **Calculate.** `left.radians(1024)` uses the resolution stored on the left encoder. `right.radians(1024)` uses the other one. The symbol `tau` means 2π, the number of radians in one turn.

In Python, the final `if __name__ == "__main__"` block runs when you start this file as a program. C++ starts in `main`. The C++ formatting instructions print angles to four decimal places.

## Match the two results

Use your own exercise branch. These files are in the supplied examples, separate from the wheel programs you wrote earlier.

```console
$ cd ~/git/robotics_tutorials/examples/programming/oop
(no output)
```

The first line reports the left resolution in ticks per turn. The next two lines report the left and right angles in radians.

```console
$ python3 encoder.py
2048
3.1416
1.5708
```

Use one build directory for the C++ exercises in this folder.

```console
$ mkdir -p build
(no output)
```

```console
$ g++ -std=c++17 encoder.cpp -o build/encoder
(no output)
```

```console
$ ./build/encoder
2048
3.1416
1.5708
```

The left wheel made half a turn. The right made a quarter turn. Explain why the program printed two angles even though each object received the same number of ticks.

## Exercise 1 · Change only the left calibration

In both files insert one line immediately after creating `right`. Match the indentation of the surrounding lines.

```python
left.set_resolution(4096)
```

```cpp
left.set_resolution(4096);
```

Write down the three numbers you now expect. Run the Python file again.

```console
$ python3 encoder.py
4096
1.5708
1.5708
```

Rebuild after editing the C++ file.

```console
$ g++ -std=c++17 encoder.cpp -o build/encoder
(no output)
```

```console
$ ./build/encoder
4096
1.5708
1.5708
```

Change only the left reading from `1024` to `-512`. Can you predict the sign and magnitude before running the two versions? The right angle should stay at 1.5708 rad. Undo the changes when you finish.

## Exercise 2 · Find the boundary of the class

Callers use the **public** methods. The class stores its calibration internally. Compare how the languages handle a caller that tries to change this storage directly.

| Try this in place of the setter call | What to investigate |
|---|---|
| Python · `left._counts = 1024` | Python permits the assignment. A leading underscore signals internal use. Which validation did you bypass? |
| C++ · `left.counts_ = 1024;` | The compiler rejects access to the `private` field. Find the method under `public` that allows a checked change. |

Restore the setter. Point to the lines that reject zero before division can occur. Explain what would happen if validation happened only in the constructor and a later recalibration used zero.

**Make it your own.** Add a third encoder with 1,024 ticks per turn. Give it a reading of −256 ticks. Verify that both programs report about −1.5708 rad for the new object. Keep the original two results unchanged. Save the working change on your branch.

## From a class to a library

An application might have a logger, a controller and a plotter all using this same calculation. A **library** lets each one use a shared implementation. In the next lessons the Python library uses a property for its getter and setter. The C++ library separates the class declaration and implementation.

| Task | File to inspect |
|---|---|
| Build a C++ library and link a program to it | [CMakeLists.txt](../../examples/programming/cpp/CMakeLists.txt) |
| Install a package Python can import | [pyproject.toml](../../examples/programming/py/pyproject.toml) |
| Let ROS 2 discover a program and its dependencies | [package.xml](../../examples/ros2_ws/src/mrs_source/package.xml) |

**Checkpoint.** Show a constructor or initializer, a field, a setter, a getter and a call that uses the stored value in each language. Change the calibration of one wheel while leaving the others alone.

---

[Module contents](README.md) · [Course overview](../../README.md)
