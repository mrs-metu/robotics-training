# 2.3 · Install a Python library and run a script that uses it

In [2.1](01-package-types.md) the calculation and the command to print an angle lived in one script. Suppose a logger and a plotter both need the same encoder calculation. Put it in a **library** so both scripts can import it. You will use the library in the repository and write a short executable script that tells you **which file Python actually loaded**.

There are two jobs here. The installer makes the library available to Python. The script requests a reading. Only the script needs a shebang and execute permission to run with `./`.

## Choose the Python environment

Start in your project folder.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Activate the private Python environment from [Lesson 1.3](../01-environment/03-build-tools-and-python.md). If the file is missing, complete that lesson first. Your prompt may gain the prefix `(.venv)`.

```console
$ source .venv/bin/activate
(no output)
```

Check which program will run when you type `python`. Look for `.venv/bin/python`. If it is missing, stop before installing anything.

```console
$ command -v python
/home/ada/git/robotics_tutorials/.venv/bin/python
```

Go to the Python project. In VS Code, open [pyproject.toml](../../examples/programming/py/pyproject.toml) in this same directory.

```console
$ cd examples/programming/py
(no output)
```

Find three entries. The name `lab-encoder` is the name that the package installer uses. The version is `0.1.0`. The setting `where = ["src"]` tells the packaging tool to look inside `src`. Check the spelling of the folder there.

```console
$ ls src
lab_encoder
```

If you have installed this project before, you may also see an `.egg-info` folder. Open [lab_encoder/__init__.py](../../examples/programming/py/src/lab_encoder/__init__.py). This file defines the `Encoder` class. Python uses the underscore name `lab_encoder` when importing it.

## Install a copy

`python -m pip` starts the installer for the active interpreter. The final dot means “use the project in this folder”. The option `--no-build-isolation` lets the installer use the packaging tools already in your course environment.

```console
$ python -m pip install --no-build-isolation .
…
Successfully installed lab-encoder-0.1.0
```

You may see `Building wheel` in the installer output. A **wheel** is a package archive. Here `pip` uses it to install a copy of the Python files in your environment. You run your own Python script exactly as in Lesson 2.1.

Leave the library source folder. Use a directory for generated files and small experiments. You will use it again for the loggers and response plots.

```console
$ cd ..
(no output)
```

```console
$ mkdir -p runs
(no output)
```

```console
$ cd runs
(no output)
```

Ask the installer about the distribution. Find these lines in the report.

```console
$ python -m pip show lab-encoder
Name: lab-encoder
Version: 0.1.0
…
Location: /home/ada/git/robotics_tutorials/.venv/lib/python3.12/site-packages
```

## Write an executable script that finds its library

Create `probe.py` inside **examples/programming/runs** in VS Code. The shebang selects `python3` from the current environment. The `import` line loads the package. The special attribute `__file__` records the path Python used. The final two lines make an encoder and read it.

```python
#!/usr/bin/env python3
import lab_encoder

print(lab_encoder.__file__)
wheel = lab_encoder.Encoder()
print(round(wheel.radians(1024), 4), "rad")
```

Save the file. Give yourself permission to run your script.

```console
$ chmod u+x probe.py
(no output)
```

Run it from the terminal where you activated the environment. Look for `site-packages`, the part of your environment containing installed packages.

```console
$ ./probe.py
/home/ada/git/robotics_tutorials/.venv/lib/python3.12/site-packages/lab_encoder/__init__.py
1.5708 rad
```

Run the supplied [Python tests](../../examples/programming/check_encoder.py). The dots report individual tests and your elapsed time will vary. Find the test that tries to set the resolution to zero.

```console
$ python ../check_encoder.py
...
----------------------------------------------------------------------
Ran 3 tests in 0.001s
OK
```

If you see `ModuleNotFoundError`, check `command -v python3` in this terminal. Does the path contain `.venv/bin/`? The interpreter at the top of your script must be able to import `lab_encoder`. Activating the environment in a different terminal leaves this one unchanged.

## Install an editable version

Open `src/lab_encoder/__init__.py` in the repository again. Compare its path with the one the script printed. If you edit this file, the installed copy will keep the old calculation. An **editable installation** tells Python to use your working files. The `-e` option requests that behavior. From `runs`, the project folder is one level up inside `py`.

```console
$ python -m pip install --no-build-isolation -e ../py
…
Successfully installed lab-encoder-0.1.0
```

Run the **same** probe. Which line should change?

```console
$ ./probe.py
/home/ada/git/robotics_tutorials/examples/programming/py/src/lab_encoder/__init__.py
1.5708 rad
```

You should now see `py/src` in the first line. In Docker the path may begin with `/workspaces`. The angle stays the same.

**Test the connection.** In the source file you just located, temporarily change the default `counts=4096` to `counts=2048` and save. Predict the angle for 1,024 ticks. Leave `probe.py` alone.

```console
$ ./probe.py
/home/ada/git/robotics_tutorials/examples/programming/py/src/lab_encoder/__init__.py
3.1416 rad
```

Restore `counts=4096` and save. Verify the original angle returns, then keep the editable installation for later exercises.

**Checkpoint.** On your own branch, add the two 2,048-count cases from Lesson 2.1 to `test_separate_calibrations` in [check_encoder.py](../../examples/programming/check_encoder.py). Compare with [the C++ test](../../examples/programming/cpp/check_encoder.cpp). What does the test for the right encoder prove after the left encoder changes? Run the tests again before leaving the environment.

```console
$ python ../check_encoder.py
...
----------------------------------------------------------------------
Ran 3 tests in 0.001s
OK
```

Return to the system interpreter.

```console
$ deactivate
(no output)
```

---

[Module contents](README.md) · [Course overview](../../README.md)
