# 1.3 · Set up the compiler, editor and Python environments

Begin with the checkout from [Lesson 1.2](02-terminal-and-git.md). The commands in this lesson run on Ubuntu, either directly or inside your development container.

## Install the tools

```bash
export LAB="$HOME/git/robotics-training"
cd "$LAB"
sudo apt install build-essential cmake gdb pkg-config python3-dev python3-venv \
  python3-pip python3-numpy python3-scipy python3-matplotlib \
  libgl1-mesa-dri mesa-utils libglfw3 libglfw3-dev libosmesa6 python3-yaml
command -v g++ cmake python3
g++ --version
cmake --version
pkg-config --modversion glfw3
/usr/bin/python3 --version
```

You select C++17 when compiling. Check the selected standard before building a project.

```bash
echo | g++ -std=c++17 -dM -E -x c++ - | grep __cplusplus
```

Expect `201703L`. In VS Code, install or enable **C/C++**, **CMake Tools**, **Python** and **Python Debugger**. Check that the extensions run inside the container if you chose Docker. In Module 02, set breakpoints in both encoder implementations.

## Keep the two Python environments separate

| Task | Interpreter |
|---|---|
| ROS 2 packages and nodes | Ubuntu's `/usr/bin/python3` with the ROS environment sourced. |
| Standalone libraries, plots and MuJoCo | The course virtual environment at `$LAB/.venv`. |

Read the [Python dependencies](../../requirements.txt). The pinned MuJoCo wheel provides C headers and a shared library as well as Python bindings. Keep this environment available for the C++ simulator build in [Lesson 4.2](../04-robotics/02-reference-simulation.md).

```bash
cd "$LAB"
/usr/bin/python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -c "import sys, numpy, scipy, matplotlib, mujoco; print(sys.executable, mujoco.__version__)"
mkdir -p runs
python -m pip freeze > runs/python-environment.txt
deactivate
/usr/bin/python3 -c "import numpy, scipy, matplotlib, yaml; print(numpy.__file__, yaml.__version__)"
```

Use **Python: Select Interpreter** in VS Code to locate both interpreters. Match the editor selection to the exercise. Close any activated virtual environment before using Ubuntu's ROS tools. Keep standalone packages out of the system Python installation.

## Check

In separate shells, compare `python3 -c "import sys; print(sys.executable)"` before and after activation. Find the installed NumPy module in each. If the editor disagrees with the terminal, check its selected interpreter first.

---

[Module contents](README.md) · [Course overview](../../README.md)
