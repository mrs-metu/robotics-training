# 2.3 · Build, install and import a Python package

You have edited a Python file. Your program still prints the old answer. Before changing anything else, how could you check **which file Python loaded**? You will install two versions of the same package and compare their locations.

## Choose the Python environment

In a fresh Ubuntu terminal, give the repository path a short name.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Activate the private Python environment from [Lesson 1.3](../01-environment/03-build-tools-and-python.md). If the file is missing, complete that lesson first. Your prompt may gain the prefix `(.venv)`.

```console
$ source "$LAB/.venv/bin/activate"
(no output)
```

Check which program will run when you type `python`. Look for `.venv/bin/python`. If it is missing, stop before installing anything.

```console
$ command -v python
/home/ada/git/robotics-training/.venv/bin/python
```

Go to the Python project. In VS Code, open [pyproject.toml](../../examples/programming/py/pyproject.toml) in this same directory.

```console
$ cd "$LAB/examples/programming/py"
(no output)
```

Find three entries. The name `lab-encoder` is the name that the package installer uses. The version is `0.1.0`. The setting `where = ["src"]` tells the build tool to look inside `src`. Check the spelling of the folder there.

```console
$ ls src
lab_encoder
```

A repeat build may also leave an `.egg-info` folder. Open [lab_encoder/__init__.py](../../examples/programming/py/src/lab_encoder/__init__.py). This file defines the `Encoder` class. Python will use the underscore name `lab_encoder` when importing it.

## Build a wheel

A **wheel** is a file containing a Python project ready to install. The ending is `.whl`. First create a folder to keep the wheel with your other results.

```console
$ mkdir -p "$LAB/runs/programming/dist"
(no output)
```

`python -m` runs a tool using the Python interpreter you just checked. The tool `build` reads the project description. `--wheel` asks for the wheel. `--no-isolation` uses the build tools already installed by Module 1. `--outdir` names the destination. Look for the final line.

```console
$ python -m build --wheel --no-isolation --outdir "$LAB/runs/programming/dist"
…
Successfully built lab_encoder-0.1.0-py3-none-any.whl
```

Leave the source directory. Run the remaining checks from the output folder so that a nearby source file cannot accidentally supply the answer.

```console
$ cd "$LAB/runs/programming"
(no output)
```

Check the wheel name.

```console
$ ls dist
lab_encoder-0.1.0-py3-none-any.whl
```

## Install a copy

`pip` installs Python packages. The option `--force-reinstall` replaces an earlier installation of this project in the active environment so the experiment works again. Type `dist/la` and press Tab to complete the filename. Read the last line before continuing.

```console
$ python -m pip install --force-reinstall dist/lab_encoder-0.1.0-py3-none-any.whl
…
Successfully installed lab-encoder-0.1.0
```

Ask the installer about the distribution. Find these lines in the report.

```console
$ python -m pip show lab-encoder
Name: lab-encoder
Version: 0.1.0
…
Location: /home/ada/git/robotics-training/.venv/lib/python3.12/site-packages
```

Now ask Python itself. Create `probe.py` inside **runs/programming** in VS Code. The `import` line loads the package. The special attribute `__file__` records the path Python used. The final two lines make an encoder and read it.

```python
import lab_encoder

print(lab_encoder.__file__)
wheel = lab_encoder.Encoder()
print(round(wheel.radians(1024), 4), "rad")
```

Save and run it. Look for `site-packages`, the part of your environment containing installed packages.

```console
$ python probe.py
/home/ada/git/robotics-training/.venv/lib/python3.12/site-packages/lab_encoder/__init__.py
1.5708 rad
```

Run the supplied [Python tests](../../examples/programming/check_encoder.py). The dots report individual tests and your elapsed time will vary. Find the test that tries to set the resolution to zero.

```console
$ python "$LAB/examples/programming/check_encoder.py"
...
----------------------------------------------------------------------
Ran 3 tests in 0.001s
OK
```

If you see `ModuleNotFoundError`, first check the path to `python` and the spelling of `lab_encoder`. Installing into a different interpreter's environment will leave this one unchanged.

## Install an editable version

When you work on a library, it helps to load the source you are editing. The `-e` option requests an editable installation. Use the project folder as input this time. A typical final line follows.

```console
$ python -m pip install --no-build-isolation -e "$LAB/examples/programming/py"
…
Successfully installed lab-encoder-0.1.0
```

Run the **same** probe. Which line should change?

```console
$ python probe.py
/home/ada/git/robotics-training/examples/programming/py/src/lab_encoder/__init__.py
1.5708 rad
```

You should now see `py/src` in the first line. In Docker the path may begin with `/workspaces`. The angle stays the same. Keep this editable installation for the later Python exercises.

```console
$ deactivate
(no output)
```

**Checkpoint.** On your own branch, add the two 2,048-count cases from Lesson 2.1 to `test_separate_calibrations`. Run the tests in the course environment. Compare with [the C++ test](../../examples/programming/cpp/check_encoder.cpp). What does the test for the right encoder prove after the left encoder changes?

---

[Module contents](README.md) · [Course overview](../../README.md)
