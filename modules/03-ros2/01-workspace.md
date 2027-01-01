# 3.1 · Set up a ROS 2 workspace

You will start a simulated encoder in C++, read its joint angles in Python and adjust the readings while the system runs. First you will run each node in its own terminal. Later you will start both from one launch file and record the data for replay.

The [two encoder packages](../../examples/ros2_ws/src) generate their own inputs. Build them in `~/ros_ws` through the links created in [Lesson 1.2e](../01-environment/02e-workspace-links.md). Keep the original source files in your Git clone.

## Prepare a fresh Bash terminal

Use **section 1** of [Lesson 1.6](../01-environment/06-check-the-environment.md) in each new ROS terminal. It sets `LAB`, loads the base ROS installation and puts the programs on the same local network domain. Stop after checking those settings. Keep one terminal for building. In [Lesson 3.4](04-build-and-debug.md) you will add a step in the other terminals to run your own packages.

Check which interpreter will run Python code. If the path includes `.venv`, follow the deactivation step in Lesson 1.6 first.

```console
$ command -v python3
/usr/bin/python3
```

All terminals should show the same three values.

```console
$ echo "$ROS_DISTRO $ROS_AUTOMATIC_DISCOVERY_RANGE $ROS_DOMAIN_ID"
jazzy LOCALHOST 46
```

In the build terminal enter the workspace root.

```console
$ cd ~/ros_ws
(no output)
```

Follow the link for the reader. Docker may show a path under `/workspaces`. Check the last four folders.

```console
$ readlink -f src/mrs_reader
/home/ada/git/robotics-training/examples/ros2_ws/src/mrs_reader
```

Ask colcon to look for source packages. Each row shows a package name, a path and the build type.

```console
$ colcon list
mrs_control   src/mrs_control   (ros.ament_cmake)
mrs_models    src/mrs_models    (ros.ament_cmake)
mrs_reader    src/mrs_reader    (ros.ament_python)
mrs_sim       src/mrs_sim       (ros.ament_cmake)
mrs_source    src/mrs_source    (ros.ament_cmake)
```

This module uses `mrs_source` and `mrs_reader`. Module 4 uses the other three. If a row is missing, inspect the links and repeat the linking procedure in [Lesson 1.2e](../01-environment/02e-workspace-links.md).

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

One Git repository can contain several ROS packages. `colcon list` just found the reader's source files. Does ROS also know where to find its installed program? In a fresh terminal with only the base installation, expect the following result.

```console
$ ros2 pkg prefix mrs_reader
Package not found
```

Keep this result for comparison in Lesson 3.4. The longer command `ros2 pkg list` lists every installed package visible to this shell.

## Follow the package layout

| Workspace path | What to look for |
|---|---|
| `src/` | Relative links to the packages in the Git checkout. |
| [mrs_source/package.xml](../../examples/ros2_ws/src/mrs_source/package.xml) | Package name, version, build system and dependencies. |
| [mrs_source/CMakeLists.txt](../../examples/ros2_ws/src/mrs_source/CMakeLists.txt) | C++ target, build requirements and installation path. |
| [mrs_reader/setup.py](../../examples/ros2_ws/src/mrs_reader/setup.py) and [setup.cfg](../../examples/ros2_ws/src/mrs_reader/setup.cfg) | Python executable, resource files and script destinations. |
| [launch](../../examples/ros2_ws/src/mrs_reader/launch) and [config](../../examples/ros2_ws/src/mrs_reader/config) | Nodes to start and settings to load. |
| `build/` | Intermediate build files for each package. |
| `install/` | Installed executables, package index and resources that ROS uses at runtime. |
| `log/` | Build and test logs. |

The last three directories appear as you use colcon. It orders packages by dependency. CMake builds the C++ executable. The `ros2 run` command resolves an installed executable by package and name.

## Practice generating the packages separately

Make two empty starter packages to compare with the completed examples. They will have the same names as the originals. Give them their own **practice workspace** inside the Git checkout so colcon never sees two packages with the same name in `~/ros_ws/src`.

Check your branch first. The `-C` option asks Git to work in the course folder while your shell stays in `~/ros_ws`. If you see `main`, return to [the exercise branch instructions](../01-environment/02a-clone-the-course.md).

```console
$ git -C "$LAB" branch --show-current
exercise/ada
```

Choose a name for this practice workspace. If you have already tried the exercise, choose an unused name such as `ros2-practice-2`. The variable lasts in this terminal.

```console
$ PRACTICE="$LAB/exercises/ros2-practice"
(no output)
```

Check where you are about to create files.

```console
$ echo "$PRACTICE"
/home/ada/git/robotics-training/exercises/ros2-practice
```

Create the source directory and its parents.

```console
$ mkdir -p "$PRACTICE/src"
(no output)
```

Move into it.

```console
$ cd "$PRACTICE/src"
(no output)
```

Check that the directory is empty before continuing. If files are already there, pick a fresh name above.

```console
$ ls -A
(no output)
```

Generate a C++ package. `--build-type` selects a build system. `--dependencies` lists the packages needed for C++ ROS calls and standard messages.

```console
$ ros2 pkg create mrs_source --build-type ament_cmake --dependencies rclcpp std_msgs
going to create a new package
package name: mrs_source
…
creating ./mrs_source/package.xml
…
creating ./mrs_source/CMakeLists.txt
…
```

Now generate the Python package. Before typing, identify which two words besides the package name should change.

```console
$ ros2 pkg create mrs_reader --build-type ament_python --dependencies rclpy std_msgs
going to create a new package
package name: mrs_reader
…
creating ./mrs_reader/setup.py
creating ./mrs_reader/setup.cfg
…
```

The generator may warn that no license was selected. The supplied packages also leave the license as `TODO` and use placeholder maintainer details. Review those fields before distributing a project.

Make two folders for the launch and configuration files you will write in Lesson 3.5.

```console
$ mkdir -p mrs_reader/launch mrs_reader/config
(no output)
```

Move up to the practice workspace root.

```console
$ cd "$PRACTICE"
(no output)
```

Predict the number of rows this time.

```console
$ colcon list
mrs_reader   src/mrs_reader   (ros.ament_python)
mrs_source   src/mrs_source   (ros.ament_cmake)
```

Compare these starter packages with the examples in Lessons 3.2, 3.3 and 3.5. Recreate the missing pieces here. Check which files Git sees. If you have other work, additional paths may be listed.

```console
$ git -C "$LAB" status -sb
## exercise/ada
?? exercises/
```

If you already have tracked work in `exercises/`, the new directory may appear as `exercises/ros2-practice/`. When ready, [review and commit](../01-environment/02d-first-exercise.md) just your practice source files on your exercise branch.

Return to the main workspace for the remaining commands. Leave the practice workspace out of your running ROS environment.

```console
$ cd ~/ros_ws
(no output)
```

**Design question.** Which parts of your code would still work if you read a CSV file instead of a ROS message? Keep unit conversions in ordinary functions or libraries and let the node handle message delivery.

---

[Module contents](README.md) · [Course overview](../../README.md)
