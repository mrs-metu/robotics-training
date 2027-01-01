# 3.3 · Trace the Python subscriber

Open [reader.py](../../examples/ros2_ws/src/mrs_reader/mrs_reader/reader.py) beside the [C++ publisher](../../examples/ros2_ws/src/mrs_source/src/angle_source.cpp). Match the topic names and message types in both languages.

The reader declares `offset_rad` with a default of zero. For every new sample, the callback reads the current offset, adds it to the angle and logs the result to four decimal places. It leaves the raw topic untouched.

**Predict the output.** A message contains 1.570796 rad and the current offset is 0.1 rad. What will you see in the reader terminal? What will a second subscriber see on the original topic? Identify where the code would behave differently if the reader fetched the offset only at startup.

## Follow the executable name

Open [setup.py](../../examples/ros2_ws/src/mrs_reader/setup.py) and find the `console_scripts` entry. The executable `reader` loads the `main` function from the module `mrs_reader.reader`. [setup.cfg](../../examples/ros2_ws/src/mrs_reader/setup.cfg) places that executable under the package's `lib` directory.

**Preview only.** Wait until [Lesson 3.4](04-build-and-debug.md) to run the reader. Once both packages are installed and the publisher is running in A, you will see something like this in B. The brackets contain a timestamp. The first value depends on when the reader connects.

```console
$ ros2 run mrs_reader reader
[INFO] […] [angle_reader]: 1.5708 rad
[INFO] […] [angle_reader]: 3.1416 rad
…
```

The program keeps listening until you press **Ctrl+C**. Without a publisher it can wait silently. Distinguish the package name `mrs_reader`, the executable `reader` and the running node `/angle_reader`. Which name will you use when you inspect parameters?

In the scratch package, implement the subscription and add the executable to the existing entry points. Check how the supplied reader releases its node and shuts down when you press Ctrl+C.

---

[Module contents](README.md) · [Course overview](../../README.md)
