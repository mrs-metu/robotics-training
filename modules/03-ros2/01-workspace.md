# 3.1 · Set up a ROS 2 workspace

In [Lesson 1.6](../01-environment/06-check-the-environment.md), a C++ talker sent text to a Python listener. Both came with Ubuntu's ROS installation. This time the C++ program will send the angle of a simulated wheel and Python will read it. The two programs are already in your Git checkout. How will ROS find them?

## Start with the files you have

Open a fresh Ubuntu Bash terminal. Call this your **build terminal**. The [line in `.bashrc`](../01-environment/05-install-ros.md) loads ROS 2 Jazzy automatically. Leave the Python virtual environment inactive. In Docker, open this terminal inside your course container.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Find the [two encoder packages](../../examples/ros2_ws/src). Each folder contains the files for one part of this experiment.

```console
$ ls -1 examples/ros2_ws/src
mrs_reader
mrs_source
```

In the editor, open each folder and find `package.xml`. This **manifest** tells ROS the name of the package and what it needs to run. Look for `rclcpp` in the C++ package and `rclpy` in the Python package.

## What does a package provide?

| Unit | How a consumer finds it |
|---|---|
| C++ library | Headers declare an API. CMake can discover exported targets with `find_package` and pass a target to `target_link_libraries`. A header-only library can supply just headers and build requirements. |
| Python distribution | Installation supplies importable Python modules and possibly command entry points. Python resolves imports on its module search path. |
| ROS 2 package | A `package.xml` manifest describes dependencies and the build type. Installed packages register in the ament index, a directory of resources ROS can look up by name. A package can ship executables, libraries, launch files or just robot descriptions. |

Find `find_package(rclcpp REQUIRED)` in the [publisher's CMake file](../../examples/ros2_ws/src/mrs_source/CMakeLists.txt). Which target uses this C++ library?

Now consider `rclpy`, the ROS library for Python. Ask Python's package manager where the distribution is installed. Look for `Location`. The exact path can vary with your installation. On this page `…` marks lines left out.

```console
$ python3 -m pip show rclpy
Name: rclpy
…
Location: /opt/ros/jazzy/lib/python3.12/site-packages
…
```

Ask ROS to locate the package's **share directory**. This is where you can find its manifest and other installed resources. Compare the two paths.

```console
$ ros2 pkg prefix --share rclpy
/opt/ros/jazzy/share/rclpy
```

## Give the build tools a place to work

A **workspace** is a folder where the ROS build tool, `colcon`, can find a set of packages and prepare them to run. One Git repository can contain several packages. One workspace can bring together packages from several repositories.

We will keep the editable files under `~/git`. We will use a separate folder called `~/ros_ws` for the workspace. That way generated files stay out of Git and the programs you edit have one home.

| Path | Purpose |
|---|---|
| `~/ros_ws/src` | Packages you choose to work with. You will link these to the original folders in Git. |
| `~/ros_ws/build` | Intermediate files such as the object files from the C++ compiler. |
| `~/ros_ws/install` | Executables, libraries and other resources that ROS uses at runtime. |
| `~/ros_ws/log` | Records of what happened during a build or test. |

Create just the source folder. The `-p` option also creates its parent if needed. The other three directories appear as you use `colcon`.

```console
$ mkdir -p ~/ros_ws/src
(no output)
```

Move to the workspace root, one level **above** `src`. This is where you will run `colcon` in later steps.

```console
$ cd ~/ros_ws
(no output)
```

Check what is here. If you already have a workspace, leave its contents in place. The next lesson shows you how to check for existing links.

```console
$ ls -1
src
```

**Predict the next step.** Would a tool searching inside this empty `src` folder find the encoder packages? Point to their current location. In [Lesson 3.1.1](01a-workspace-links.md), give the tool a path to them without copying any source files.

---

[Module contents](README.md) · [Course overview](../../README.md)
