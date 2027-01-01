# 2.4 · Pass an encoder by value, reference or pointer

A calibration routine receives the left wheel encoder. It sets a new resolution and returns. Will the rest of your program see the change? The key is whether the routine modified the caller's object or a copy.

These exercises use the libraries from [2.2](02-cpp-build.md) and [2.3](03-python-package.md). You will compare identical observations in both languages.

## Read the library interface

In [2.1.2](01b-objects.md) both programs used explicit getter and setter methods. The Python library now exposes the same operations as a **property**. Open its [class definition](../../examples/programming/py/src/lab_encoder/__init__.py). Find `@property` above the getter and `@resolution.setter` above the setter. Compare them with the C++ [header](../../examples/programming/cpp/encoder.hpp) and [method definitions](../../examples/programming/cpp/encoder.cpp).

| Task | Python | C++ |
|---|---|---|
| Create the default 4,096-count encoder | `left = Encoder()` | `Encoder left;` |
| Read its resolution | `left.resolution` | `left.resolution()` |
| Change its resolution | `left.resolution = 2048` | `left.set_resolution(2048);` |

In Python, the assignment in the last row runs the setter. Find where each language checks for a positive number before saving it.

## Follow the object through three calls

Start at the bottom of each file. Each time you see a print operation, write the resolution you think `left` will hold.

[Python · calibrate.py](../../examples/programming/oop/calibrate.py) · [C++ · calibrate.cpp](../../examples/programming/oop/calibrate.cpp)

<!-- compare: examples/programming/oop/calibrate.py | examples/programming/oop/calibrate.cpp -->

### 1 · A temporary copy

In C++, `Encoder item` takes the argument **by value**. Here the function receives a copy of the encoder. In Python, `copy(item)` explicitly creates a second object. That is enough for this encoder because its only state is a number. A shallow copy of an object containing a list can still share the list.

Both versions set the temporary object to 2,048. What happens to that temporary object when `on_copy` returns?

### 2 · The original object

A C++ **reference** gives another name to an existing object. The `&` in `Encoder& item` makes `item` refer to `left`. In Python, `item` initially names the same object that the caller supplied. Assigning `item.resolution` changes that object. Writing `item = Encoder()` instead would give the local name a new object.

### 3 · An optional encoder

In C++, a **pointer** holds an address or a null value. Notice that the `&` symbol has different roles in a declaration and an expression.

| Read this line | Meaning |
|---|---|
| `void optional(Encoder* item)` | A pointer is passed into the function. The function returns no value. |
| `optional(&left);` | Take the address of `left` and pass it to the function. |
| `item->set_resolution(1024);` | Follow the pointer to the object and call its setter. |
| `optional(nullptr);` | Pass no encoder. Check for this before following the pointer. |

Python uses `None` to express absence here. It lets us exercise the same behavior without taking a memory address. Both programs return early when the encoder is missing.

## Test your predictions

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Use the environment where you installed `lab_encoder`.

```console
$ source .venv/bin/activate
(no output)
```

```console
$ cd examples/programming/oop
(no output)
```

```console
$ python calibrate.py
4096
2048
1024
no encoder
```

In C++, `-I ../cpp` tells the compiler where to look for `encoder.hpp`. The adjacent `cpp` folder contains the library implementation from Lesson 2.2. The file called `encoder.cpp` in the current folder is the separate, stand-alone example from 2.1.2.

```console
$ mkdir -p build
(no output)
```

```console
$ g++ -std=c++17 -I ../cpp calibrate.cpp ../cpp/encoder.cpp -o build/calibrate
(no output)
```

```console
$ ./build/calibrate
4096
2048
1024
no encoder
```

## Exercise · Change who owns the calibration

Make a prediction first, then edit and run both programs. Rebuild C++ after each change.

1. Change the Python line `local = copy(item)` to `local = item`. In the C++ signature of `on_copy` change `Encoder item` to `Encoder& item`. The first printed value should now be 2,048. Explain why both programs changed.
2. Restore both lines. Set the value inside `optional` to 512. Only the third number should change. Why does the last message remain the same?
3. In C++ only, add `const` before `Encoder&` in `on_original`. Read the compiler error. Find the operation that tries to write through a read-only reference. Restore the working signature, rebuild and verify the original output.

Leave the Python environment.

```console
$ deactivate
(no output)
```

**Checkpoint.** Point to the line that creates `left`. Who keeps it alive? In C++, the pointer in `optional` borrows access. Once `left` goes out of scope, using a saved address to reach it would be unsafe. Show how the read-only reference in [main.cpp](../../examples/programming/cpp/main.cpp) lets a function inspect the original encoder.

---

[Module contents](README.md) · [Course overview](../../README.md)
