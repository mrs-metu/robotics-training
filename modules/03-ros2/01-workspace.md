# 3.1 · Set up a ROS 2 workspace

You will start a simulated encoder in C++, read its joint angles in Python and adjust the readings while the system runs. First you will run each node in its own terminal. Later you will start both from one launch file and record the data for replay.

The [two encoder packages](../../examples/ros2_ws/src) generate their own inputs. Build them in `~/ros_ws` through the links created in [Lesson 1.2](../01-environment/02-terminal-and-git.md). Keep the original source files in your Git clone.

## Prepare a fresh Bash terminal

Open a terminal in Ubuntu, as in [Lesson 1.6](../01-environment/06-check-the-environment.md). If your prompt shows an active virtual environment, run `deactivate` first. Keep the project’s `.venv` for non-ROS work.

```bash
export LAB="$HOME/git/robotics-training"
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=46
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
command -v python3
echo "$ROS_DISTRO"
cd "$HOME/ros_ws"
readlink -f src/mrs_reader
colcon list
```

Check for `/usr/bin/python3`, `jazzy` and five packages. This module uses `mrs_source` and `mrs_reader`. Module 4 uses `mrs_models`, `mrs_sim` and `mrs_control`. If a path is missing, inspect `ls -l ~/ros_ws/src` and rerun `bash "$LAB/tools/git/link_workspace.sh"`. Repeat the terminal setup in every new ROS terminal. Keep one terminal for building. After the first build you will add one extra command in the terminals that run nodes.

## What does a package provide?

| Unit | How a consumer finds it | Try it |
|---|---|---|
| C++ library | Headers declare an API. CMake can discover exported targets with `find_package` and pass a target to `target_link_libraries`. A header-only library can supply just headers and build requirements. | Find `find_package(rclcpp REQUIRED)` in the publisher's CMake file. Identify which target needs it. |
| Python distribution | Installation supplies importable Python modules and possibly command entry points. Python resolves imports on its module search path. | Use `/usr/bin/python3 -c "import rclpy; print(rclpy.__file__)"` after sourcing Jazzy. |
| ROS 2 package | A `package.xml` manifest describes dependencies and the build type. Installed packages register in the ament index. A package can ship executables, libraries, launch files or just robot descriptions. | Run `ros2 pkg prefix --share rclpy`. Compare this directory with the Python module path above. |

One Git repository may contain several ROS packages. `colcon list` discovers source packages in a workspace. `ros2 pkg list` sees installed packages available to the current shell. Before your first build, predict which list will contain `mrs_reader`. Check again after sourcing the overlay in Lesson 3.4.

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

Use a separate exercise workspace under your Git checkout. Keep it outside `~/ros_ws/src` to avoid discovering duplicate package names. Confirm your active branch starts with `exercise/`. Use an unused folder and the same terminal for this block.

```bash
git -C "$LAB" branch --show-current
mkdir -p "$LAB/exercises"
PRACTICE="$(mktemp -d "$LAB/exercises/ros2-practice-XXXXXX")"
mkdir -p "$PRACTICE/src"
cd "$PRACTICE/src"
ros2 pkg create mrs_source --build-type ament_cmake \
  --dependencies rclcpp std_msgs
ros2 pkg create mrs_reader --build-type ament_python \
  --dependencies rclpy std_msgs
mkdir -p mrs_reader/launch mrs_reader/config
cd "$PRACTICE"
colcon list
echo "$PRACTICE"
cd "$HOME/ros_ws"
```

These commands create skeletons. The generator may warn that no license was selected. The supplied packages also leave the license as `TODO` and use placeholder maintainer details. Review those fields before distributing a project.

Compare your skeletons with the examples as you work through lessons 3.2, 3.3 and 3.5. Recreate the missing pieces in the scratch workspace for practice. Save the printed path. Run `git -C "$LAB" status -sb` and commit the files you create under the exercise's `src/` directory to your own branch. Use `~/ros_ws` for the remaining commands and keep the scratch workspace out of your active ROS environment.

**Design question.** Which parts of your code would still work if you read a CSV file instead of a ROS message? Keep unit conversions in ordinary functions or libraries and let the node handle message delivery.

---

[Module contents](README.md) · [Course overview](../../README.md)
