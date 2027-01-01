# 2.4 · Copies, references and pointers

Two functions use the left encoder. One changes the calibration from 4,096 to 2,048. Should the other function see the change? The answer depends on whether both functions use the **same object** or separate copies.

We will test this inside one running program. You will use the C++ and Python encoders from Lessons 2.2 and 2.3. The [two-thread logging experiment](04b-threads.md) builds on the same idea.

## Give one Python object two names

Open a fresh terminal and go to the course directory.

```console
$ cd ~/git/robotics-training
(no output)
```

Activate the environment containing your installed Python encoder.

```console
$ source .venv/bin/activate
(no output)
```

Move to your own source folder.

```console
$ cd exercises/encoder
(no output)
```

Create `calibrate.py` in this directory. A **reference** lets you reach an existing object. The assignment `other = left` gives a second name to the same encoder. For the second experiment, `copy(left)` makes another encoder starting with the same calibration.

```python
from copy import copy
from lab_encoder import Encoder

left = Encoder()
other = left
other.resolution = 2048
print("two names", left.resolution, other.resolution)

spare = copy(left)
spare.resolution = 1024
print("a copy", left.resolution, spare.resolution)
```

Before you run it, point to the two lines that change a resolution. Which one also changes the reading you get through `left`?

```console
$ python calibrate.py
two names 2048 2048
a copy 2048 1024
```

Here a simple copy works because the encoder only holds an integer. An object containing a list can still share that list with its copy. Leave the Python environment before the C++ experiment.

```console
$ deactivate
(no output)
```

## Compare three ways to pass a C++ object

Create `calibrate.cpp` in the same folder. Read the three function headings first. The punctuation immediately after `Encoder` changes what each function receives.

```cpp
#include "encoder.hpp"
#include <iostream>

void by_value(Encoder item) {
    item.set_resolution(2048);
}

void by_reference(Encoder& item) {
    item.set_resolution(2048);
}

void by_pointer(Encoder* item) {
    if (item == nullptr) {
        std::cout << "no encoder\n";
        return;
    }
    item->set_resolution(1024);
}

int main() {
    Encoder left;
    by_value(left);
    std::cout << "value " << left.resolution() << "\n";
    by_reference(left);
    std::cout << "reference " << left.resolution() << "\n";
    by_pointer(&left);
    std::cout << "pointer " << left.resolution() << "\n";
    by_pointer(nullptr);
}
```

- `void` means the function returns no result. It can still change the object it receives.
- `Encoder item` makes a local **copy**. That copy disappears when the function returns.
- `Encoder& item` gives the function a **reference** to the original object. A change through `item` changes `left`.
- `Encoder* item` receives a **pointer**, a value that can store an object's address. In a call, `&left` asks for that address. The arrow in `item->set_resolution` uses the pointer to reach the object.
- `nullptr` means no object was supplied. The early `return` prevents use of an empty pointer.

## Test your predictions

Write down three numbers and one message. Now identify the supplied files you need. The path starts with `../..` because you are inside `exercises/encoder`, two directories below the course root.

```console
$ cpp=../../examples/programming/cpp
(no output)
```

Check the header location.

```console
$ ls "$cpp/encoder.hpp"
../../examples/programming/cpp/encoder.hpp
```

Use the existing `build` directory from Lesson 2.1a. `-I` adds a folder where the compiler can find the header. You must also supply the file containing the method definitions.

```console
$ g++ -std=c++17 -I "$cpp" calibrate.cpp "$cpp/encoder.cpp" -o build/calibrate
(no output)
```

```console
$ ./build/calibrate
value 4096
reference 2048
pointer 1024
no encoder
```

**Who keeps the object alive?** Here `main` creates `left`. Each function can use it only while it exists. The pointer borrows access. Keeping that address after `left` goes out of scope would leave a pointer to an object that no longer exists.

**Checkpoint.** Reopen [main.cpp](../../examples/programming/cpp/main.cpp). Its reader uses `const Encoder&`. Which character avoids copying? Which word would prevent the reader from calling a setter? Try changing the argument of `by_reference` to `const Encoder&` in your own file. Predict the compiler error and restore the working version afterwards.

---

[Module contents](README.md) · [Course overview](../../README.md)
