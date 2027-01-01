# 2.4b · Read two wheels with threads

Imagine two people writing measurements on the same sheet. Both see line 17 is free. If they start writing at once, a reading can disappear. What rule would let them take measurements independently while sharing the sheet?

A **thread** is a sequence of work inside a running program. The C++ and Python examples each use two worker threads. One records the left wheel. The other records the right. The operating system can pause one thread and let the other continue. The order of their readings can change between runs.

## Know what a correct log looks like

Each wheel reports 100 readings numbered 0 through 99. The left encoder adds a tick each time. The right subtracts a tick. At number 1, expect opposite signs. The program saves the results in a **CSV** file, a text file with a comma between fields.

| Field | Meaning | Example |
|---|---|---|
| `sensor` | Which wheel reported the measurement | `left` |
| `sequence` | Which reading from that wheel | `1` |
| `angle_rad` | Rotation in radians | About `0.001534` |

There should be 200 measurements and a heading line. Two rows with the same wheel **and** sequence number would be a problem even if the total were correct.

## Run both programs

Open a fresh terminal. You need the build from [Lesson 2.2](02-cpp-build.md) and the installed Python package from [Lesson 2.3](03-python-package.md).

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Activate the Python environment.

```console
$ source "$LAB/.venv/bin/activate"
(no output)
```

Move into the folder where you want both programs to save their results. Each run replaces its own previous CSV there.

```console
$ cd "$LAB/runs/programming"
(no output)
```

Run the C++ logger.

```console
$ ./build/log_angles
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
$ python "$LAB/examples/programming/log_angles.py"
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
$ python "$LAB/examples/programming/check_logs.py"
cpp_angles.csv passed. All 200 unique sample keys and their angles verified.
python_angles.csv passed. All 200 unique sample keys and their angles verified.
```

## Find the shared operation

Open [log_angles.cpp](../../examples/programming/cpp/log_angles.cpp) and [log_angles.py](../../examples/programming/log_angles.py) side by side. Find the function called `record` in each. One worker receives direction `1` and the other `-1`. The loop repeats the calculation for each sequence number.

A **mutex**, short for mutual exclusion, allows only one cooperating thread at a time into a protected part of the program. A worker takes the lock, updates **both** the list and the counter, then releases it. Both workers use the same lock.

| Operation | C++ | Python |
|---|---|---|
| Start a worker | Construct a `std::thread` | Create a `Thread` and call `start()` |
| Take the shared lock | Create `std::lock_guard` with `mutex` | Enter `with lock` |
| Add a measurement | `samples.push_back` | `samples.append` |
| Release the lock | Leave the loop body's braces for this iteration | Leave the indented `with` block |
| Wait until a worker finishes | `join()` | `join()` |

The angle calculation happens before taking the lock. Writing the file happens after both workers finish. Find those boundaries in the code. What extra work would one worker have to wait for if the other wrote to disk while holding the lock?

## Make the count pass and the data fail

Use only the generated `python_angles.csv`. Save a copy under a new name before editing. The following command assumes the backup name is unused.

```console
$ cp python_angles.csv original.csv
(no output)
```

In VS Code replace the third line with an exact copy of the second line. Save the file. The total line count remains 201. Run the verifier again. A traceback lists the operations that led to the error. Read its **last line**. The wheel name depends on the first data row.

```console
$ python "$LAB/examples/programming/check_logs.py"
cpp_angles.csv passed. All 200 unique sample keys and their angles verified.
…
ValueError: python_angles.csv has unexpected or duplicate sample ('left', 0)
```

Regenerate the damaged file.

```console
$ python "$LAB/examples/programming/log_angles.py"
200 samples in python_angles.csv
```

Check that the data pass again.

```console
$ python "$LAB/examples/programming/check_logs.py"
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
