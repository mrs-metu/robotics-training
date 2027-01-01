# 2.1b · Give each encoder its own calibration

A two-wheel robot has two encoders. Suppose the left one reports 2,048 ticks per turn and the right one reports 4,096. Each reports 1,024 ticks. Are both wheels pointing the same way?

## Turn the calculation into a function

Open a fresh Ubuntu terminal.

```console
$ cd ~/git/robotics-training/exercises/encoder
(no output)
```

In VS Code, create `pair.py` in this folder. Enter the following and save it. Use **four spaces** before the line starting with `return`. Leave the two calls to `print` at the left margin.

```python
def radians(ticks, counts_per_turn):
    return 6.283185307179586 * ticks / counts_per_turn

print("left", round(radians(1024, 2048), 4))
print("right", round(radians(1024, 4096), 4))
```

A **function** is a named set of instructions. The `def` line gives this function its name and lists the inputs it needs. The indented line belongs to that function. When Python reaches `radians(1024, 2048)`, it assigns those two inputs in order, calculates the angle and sends the answer back with `return`. The caller decides whether to print it.

```console
$ python3 pair.py
left 3.1416
right 1.5708
```

The left wheel has turned twice as far. Look at the two calls again. What could go wrong if you had to remember the correct second number for every reading?

## Keep the calibration with the sensor

A **class** defines what one kind of thing can remember and do. Each individual thing created from that definition is an **object**. Here each encoder remembers a resolution and can convert a tick reading. In a new file named `objects.py`, enter the following.

```python
class Encoder:
    def __init__(self, counts):
        self.counts = counts

    def radians(self, ticks):
        return 6.283185307179586 * ticks / self.counts

left = Encoder(2048)
right = Encoder(4096)
print("left", round(left.radians(1024), 4))
print("right", round(right.radians(1024), 4))
```

Both `def` lines belong to `Encoder`. They are indented four spaces. Each function body is indented another four. Functions attached to an object are called **methods**.

1. `left = Encoder(2048)` creates an encoder. Python calls `__init__` to set it up. The name has two underscores on each side.
2. `self` refers to the particular encoder receiving the call. `self.counts` stores 2,048 on the left encoder and 4,096 on the right.
3. `left.radians(1024)` calls the method on the left object. Python supplies `self` for you. Only the new measurement goes inside the parentheses.

```console
$ python3 objects.py
left 3.1416
right 1.5708
```

Insert `left.counts = 4096` just before the first print line. Predict both answers and save.

```console
$ python3 objects.py
left 1.5708
right 1.5708
```

## Read the lab's version

Open [the Python class](../../examples/programming/py/src/lab_encoder/__init__.py) and [the C++ class](../../examples/programming/cpp/encoder.hpp). Look for `4096`. It is the default value when someone creates an encoder without specifying a resolution.

Our first version accepts even zero counts per turn. The next conversion would divide by zero. The supplied classes check a new resolution **before saving it**. A **setter** is the operation that checks and changes a value. A **getter** reads it.

| Operation | Python | C++ |
|---|---|---|
| Create one encoder | `left = Encoder(2048)` | `Encoder left(2048);` |
| Read the calibration | `left.resolution` | `left.resolution()` |
| Change it | `left.resolution = 4096` | `left.set_resolution(4096);` |
| Convert a measurement | `left.radians(1024)` | `left.radians(1024);` |

In Python, `@property` connects a read to the getter. `@resolution.setter` connects an assignment to the setter. The leading underscore on `_counts` tells callers that this variable is meant for internal use. In C++, the compiler enforces the `private` section. Callers use the methods in `public`. Follow the setter into [encoder.cpp](../../examples/programming/cpp/encoder.cpp). Find the line that refuses a nonpositive resolution.

## Why package this code?

A logger, a controller and a plotter might all need the same angle calculation. Keeping it in one **library** lets several programs use the same tested code. Each kind of package answers a different question.

| What do I want to do? | Where to look |
|---|---|
| Build and link a C++ library | [CMakeLists.txt](../../examples/programming/cpp/CMakeLists.txt) names the files and the programs that use them. |
| Install code that Python can import | [pyproject.toml](../../examples/programming/py/pyproject.toml) identifies the project and the directory containing its package. |
| Let ROS 2 discover a program or its configuration | [package.xml](../../examples/ros2_ws/src/mrs_source/package.xml) identifies a ROS package and the other software it needs. |

**Checkpoint.** Which numbers describe the sensor, and which number is a new reading? Show where to change the calibration for just one wheel. In the next lesson you will build the C++ version of this same calculation.

---

[Module contents](README.md) · [Course overview](../../README.md)
