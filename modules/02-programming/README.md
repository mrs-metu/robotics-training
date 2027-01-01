# 02 · Building and packaging software

**Weeks 3–5** · Read the same encoder in Python and C++. Start with one number, then give each wheel its own calibration. By the end you will have two working programs that record measurements from two threads. No physical sensor or previous coding experience is required.

## Object-oriented programming in two languages

Open the [paired source files](../../examples/programming/oop/) in VS Code. In the course pages, compare the Python and C++ implementations side by side. Read the same operation in each language, predict what changes, then make one edit in both. After an edit, run the saved Python script directly or recompile the C++ program before running it.

| Exercise | Python | C++ | Your change |
|---|---|---|---|
| Class, constructor, getter and setter | [encoder.py](../../examples/programming/oop/encoder.py) | [encoder.cpp](../../examples/programming/oop/encoder.cpp) | Recalibrate only one wheel. |
| Copies, references and pointer arguments | [calibrate.py](../../examples/programming/oop/calibrate.py) | [calibrate.cpp](../../examples/programming/oop/calibrate.cpp) | Choose which object changes. |
| Inheritance, overriding and polymorphism | [sensors.py](../../examples/programming/oop/sensors.py) | [sensors.cpp](../../examples/programming/oop/sensors.cpp) | Add a stalled sensor. |
| Threads and a shared mutex | [wheels.py](../../examples/programming/oop/wheels.py) | [wheels.cpp](../../examples/programming/oop/wheels.cpp) | Change one wheel's increment. |

## How to use these pages

Keep this page open next to VS Code. Use the Ubuntu environment you prepared in [Module 1](../01-environment/README.md). Read one example, predict the answer and type just its command. Wait until the prompt returns before continuing. If an example shows `(no output)`, a quiet return is the expected result. Long reports show the lines to look for. The symbol `…` marks skipped lines. Each lesson starts in a fresh terminal and uses the files you saved in earlier lessons.

| Lesson | What you will do |
|---|---|
| [2.1 · Your first wheel reading in Python](01-package-types.md) | Make a script executable, then change one number and run it again. |
| [2.1.1 · Build the same reading in C++](01a-first-cpp.md) | Edit both files and see why only C++ needs recompiling. |
| [2.1.2 · Write the same encoder class in Python and C++](01b-objects.md) | Turn a calculation into a function, then create two objects. |
| [2.2 · Compile and link a C++ library](02-cpp-build.md) | Trace one call through three files. Build it with CMake. |
| [2.2.1 · Find an installed library](02a-install.md) | Diagnose a missing library and run a program from its installed folder. |
| [2.3 · Install a Python library and run a script that uses it](03-python-package.md) | Discover which copy of a file Python actually reads. |
| [2.4 · Pass an encoder by value, reference or pointer](04-objects-and-threads.md) | Predict which encoder a calibration change affects. |
| [2.4.1 · Give two sensors the same interface](04a-sensors.md) | Override a method and change sensors without rewriting the caller. |
| [2.4.2 · Read two wheels with threads](04b-threads.md) | Protect a shared measurement list and find a duplicate reading. |
| [2.5 · Read a step-response plot](05-step-response.md) | Check a simulated angle against a prediction. |
| [2.6 · References and independent practice](06-resources.md) | Use a manual to answer a question about your own program. |

**Pace yourself.** In the first week, work through 2.1–2.1.2. In the second, compile a C++ library and install a Python library in 2.2–2.3. In the third, compare the sensors and their readings in 2.4–2.6. Stop at any checkpoint and practise the same operation with a new value before moving on.

[Course overview](../../README.md) · [Previous module](../01-environment/README.md) · [Next module](../03-ros2/README.md)
