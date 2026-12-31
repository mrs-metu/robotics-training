# 2.4 · Object design, ownership and concurrent measurements

Use the CMake build from Lesson 2.2 and the installed Python package from Lesson 2.3. Before running the examples, predict what should remain identical across runs if the operating system changes the order of the threads.

## Design exercises

| Exercise | C++ | Python | Evidence |
|---|---|---|---|
| Calibrate an encoder | Private state, a `const` reader and a setter | The `_counts` convention and `@property` | A zero resolution is rejected and the prior value survives. |
| Swap two sensors | Abstract `Sensor`, virtual destructor, `read() const` and `override` | Two classes with the same interface, optionally using `abc.ABC` | Switch from a constant sensor to a noisy one without editing the logger. |
| Share state | A copy, `const&`, borrowed pointer and `unique_ptr` | References, mutation and copying | Identify the object that changed after each call and who controls its lifetime. |
| Log measurements | `std::thread`, `std::mutex`, `std::lock_guard` and `join` | `threading.Thread`, `Lock`, `with` and `join` | Each producer supplies 100 valid records. |

## Run two producers

Read the [C++ logger](../../examples/programming/cpp/log_angles.cpp) and [Python logger](../../examples/programming/log_angles.py). Each sensor emits a name, a sequence number from 0 through 99 and an angle. The right encoder turns in the opposite direction. Both loggers protect the list update and counter increment with one lock. File writing starts after both threads have joined, outside the lock.

```bash
source "$LAB/.venv/bin/activate"
src="$LAB/examples/programming"
cd "$LAB/runs/programming"
./build/log_angles
python "$src/log_angles.py"
head cpp_angles.csv python_angles.csv
python "$src/check_logs.py"
```

The [verifier](../../examples/programming/check_logs.py) checks all 200 distinct sensor–sequence pairs and the angle for each pair, independent of row order. In [CMakeLists.txt](../../examples/programming/cpp/CMakeLists.txt), find `find_package(Threads REQUIRED)` and the `Threads::Threads` target. Standard CPython 3.12 has a global interpreter lock, so CPU-bound Python code does not automatically speed up across cores when you add threads.

**Try independently.** Save a copy of one CSV. Replace one data row with another row from the same file. The row count stays at 200. Predict which check will fail, run the verifier and regenerate the original file. Then implement the two sensor classes in the design table.

---

[Module contents](README.md) · [Course overview](../../README.md)
