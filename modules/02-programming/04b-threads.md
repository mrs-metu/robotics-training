# 2.4.2 · Read two wheels with threads

Imagine two people writing measurements on the same sheet. Both see line 17 is free. If they start writing at once, a reading can disappear. What rule would let them take measurements independently while sharing the sheet?

A **thread** is a sequence of work inside a running program. The C++ and Python examples each use two worker threads. One records the left wheel. The other records the right. The operating system can pause one thread and let the other continue. The order of their readings can change between runs.

## Give two threads the same object

Start with a small class, `WheelLog`. Its two fields count all readings and add their signed increments. One worker records +1 tick a hundred times. The other records −1 tick a hundred times. Predict both totals.

[Python · wheels.py](../../examples/programming/oop/wheels.py) · [C++ · wheels.cpp](../../examples/programming/oop/wheels.cpp)

<!-- compare: examples/programming/oop/wheels.py | examples/programming/oop/wheels.cpp -->

Trace the programs from the bottom.

1. The main thread creates **one** `WheelLog`. Python passes the method `log.record` to each worker. C++ passes `&WheelLog::record`, the member function to call, and `&log`, the address of the object that should receive it.
2. The two workers start independently. C++ starts each worker when you construct its `std::thread`. In Python you call `start()` on each `Thread`. The comma in `(1,)` makes a one-element argument tuple.
3. Both workers need to update the same count and sum. A **mutex** is a lock that lets only one cooperating worker at a time enter that part of the code. Python takes the lock with `with`. The C++ lock guard takes it on construction. Both release it at the end of the protected block.
4. A call to `join()` makes the caller wait until the corresponding worker finishes. Only then, after both joins, does `report` read the totals. That is why this method can read the fields without taking the lock.

An occasional change in the order of updates is normal. Both totals should stay the same. The two tasks can overlap in time even on one processor. The goal is to verify the results under different schedules.

```console
$ cd ~/git/robotics_tutorials/examples/programming/oop
(no output)
```

```console
$ python3 wheels.py
200 readings
0 ticks
```

Build the C++ example. The option `-pthread` requests thread support.

```console
$ mkdir -p build
(no output)
```

```console
$ g++ -std=c++17 -pthread wheels.cpp -o build/wheels
(no output)
```

```console
$ ./build/wheels
200 readings
0 ticks
```

**Your turn.** Change the right wheel's increment to −2 in each language. Leave the left at +1. Before running, calculate each worker's contribution. Recompile C++, then run both programs and check for 200 readings and −100 ticks. Locate the two updates that must be protected together. Why would giving each worker its own mutex fail to protect a shared object?

## Record the individual measurements

A total of 200 alone cannot tell you whether a worker wrote the same measurement twice. The supplied loggers save a separate row for every measurement so that you can check the actual data.

Each wheel reports 100 readings numbered 0 through 99. The left encoder adds a tick each time. The right subtracts a tick. At number 1, expect opposite signs. The program saves the results in a **CSV** file, a text file with a comma between fields.

| Field | Meaning | Example |
|---|---|---|
| `sensor` | Which wheel reported the measurement | `left` |
| `sequence` | Which reading from that wheel | `1` |
| `angle_rad` | Rotation in radians | About `0.001534` |

There should be 200 measurements and a heading line. Two rows with the same wheel **and** sequence number would be a problem even if the total were correct.

## Run the two CSV loggers

Return to the project root. You need the build from [Lesson 2.2](02-cpp-build.md) and the installed Python package from [Lesson 2.3](03-python-package.md).

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Activate the Python environment.

```console
$ source .venv/bin/activate
(no output)
```

Move into the folder where you want both programs to save their results. Each run replaces its own previous CSV there.

```console
$ cd examples/programming/runs
(no output)
```

Run the C++ logger.

```console
$ ../cpp/build/log_angles
200 samples in cpp_angles.csv
```

Ask `head` to show the first three lines. Your first readings may come from the right wheel instead.

```console
$ head -n 3 cpp_angles.csv
sensor,sequence,angle_rad
left,0,0
left,1,0.0015339807878856412
```

Run the Python logger from the same folder. The path after `python` identifies the script. Where does it save its data?

```console
$ python ../log_angles.py
200 samples in python_angles.csv
```

Compare its first rows. Different ways of printing zero are harmless.

```console
$ head -n 3 python_angles.csv
sensor,sequence,angle_rad
left,0,0.0
left,1,0.0015339807878856412
```

`wc -l` counts lines. Explain the extra line.

```console
$ wc -l cpp_angles.csv
201 cpp_angles.csv
```

Run the [verifier](../../examples/programming/check_logs.py). It checks each wheel and sequence pair exactly once and computes the expected angle for that pair.

```console
$ python ../check_logs.py
cpp_angles.csv passed. All 200 unique sample keys and their angles verified.
python_angles.csv passed. All 200 unique sample keys and their angles verified.
```

## Find the shared operation

Open [log_angles.cpp](../../examples/programming/cpp/log_angles.cpp) and [log_angles.py](../../examples/programming/log_angles.py) side by side. Find the function called `record` in each. One worker receives direction `1` and the other `-1`. The loop repeats the calculation for each sequence number.

Compare this with `WheelLog`. This time a worker updates **both** a list of samples and the counter while holding the shared lock. Use these excerpts to locate the matching operations.

```python
with lock:
    samples.append((name, index, angle))
    count += 1
```

```cpp
std::lock_guard<std::mutex> lock(mutex);
samples.push_back({name, index, angle});
++count;
```

The angle calculation happens before taking the lock. Writing the file happens after both workers finish. Find those boundaries in the code. What extra work would one worker have to wait for if the other wrote to disk while holding the lock?

## Make the count pass and the data fail

Use only the generated `python_angles.csv`. Save a copy under a new name before editing. The following command assumes the backup name is unused.

```console
$ cp python_angles.csv original.csv
(no output)
```

In VS Code replace the third line with an exact copy of the second line. Save the file. The total line count remains 201. Run the verifier again. A traceback lists the operations that led to the error. Read its **last line**. The wheel name depends on the first data row.

```console
$ python ../check_logs.py
cpp_angles.csv passed. All 200 unique sample keys and their angles verified.
…
ValueError: python_angles.csv has unexpected or duplicate sample ('left', 0)
```

Regenerate the damaged file.

```console
$ python ../log_angles.py
200 samples in python_angles.csv
```

Check that the data pass again.

```console
$ python ../check_logs.py
cpp_angles.csv passed. All 200 unique sample keys and their angles verified.
python_angles.csv passed. All 200 unique sample keys and their angles verified.
```

Leave the Python environment.

```console
$ deactivate
(no output)
```

**Checkpoint.** Identify the data both workers share. Show the lines that must run together. Explain what is allowed to change between correct runs and what must stay the same.

---

[Module contents](README.md) · [Course overview](../../README.md)
