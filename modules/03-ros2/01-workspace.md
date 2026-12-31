# 3.1 · Set up a ROS 2 workspace

You will start a simulated encoder in C++, read its joint angles in Python and adjust the readings while the system runs. First you will run each node in its own terminal. Later you will start both from one launch file and record the data for replay.

The [example workspace](../../examples/ros2_ws/src) already contains both packages. It generates its own inputs and runs independently of Module 2.

## Prepare a fresh Bash terminal

Open a terminal at the repository root, as in lesson 1.6. If your prompt shows an active virtual environment, run `deactivate` first. Keep the project’s `.venv` for non-ROS work.

```bash
export LAB="$PWD"
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=46
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
command -v python3
echo "$ROS_DISTRO"
cd "$LAB/examples/ros2_ws"
colcon list
```

Check for `/usr/bin/python3`, `jazzy`, `mrs_source` and `mrs_reader`. Repeat this setup in every new ROS terminal. Keep one terminal for building. After the first build you will add one extra command in the terminals that run nodes.

## Follow the package layout

| Workspace path | What to look for |
|---|---|
| `src/` | Source packages tracked in Git. |
| [mrs_source/package.xml](../../examples/ros2_ws/src/mrs_source/package.xml) | Package name, version, build system and dependencies. |
| [mrs_source/CMakeLists.txt](../../examples/ros2_ws/src/mrs_source/CMakeLists.txt) | C++ target, build requirements and installation path. |
| [mrs_reader/setup.py](../../examples/ros2_ws/src/mrs_reader/setup.py) and [setup.cfg](../../examples/ros2_ws/src/mrs_reader/setup.cfg) | Python executable, resource files and script destinations. |
| [launch](../../examples/ros2_ws/src/mrs_reader/launch) and [config](../../examples/ros2_ws/src/mrs_reader/config) | Nodes to start and settings to load. |
| `build/` | Intermediate build files for each package. |
| `install/` | Installed executables, package index and resources that ROS uses at runtime. |
| `log/` | Build and test logs. |

The last three directories appear as you use colcon. It orders packages by dependency. CMake builds the C++ executable. The `ros2 run` command resolves an installed executable by package and name.

## Practice generating the packages separately

Use a new scratch workspace so you never create duplicate packages inside the example. Use the same terminal for this entire block.

```bash
mkdir -p "$LAB/runs"
PRACTICE="$(mktemp -d "$LAB/runs/ros2-practice-XXXXXX")"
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
cd "$LAB/examples/ros2_ws"
```

These commands create skeletons. The generator may warn that no license was selected. The supplied packages also leave the license as `TODO` and use placeholder maintainer details. Review those fields before distributing a project.

Compare your skeletons with the examples as you work through lessons 3.2, 3.3 and 3.5. Recreate the missing pieces in the scratch workspace for practice. Use the supplied workspace for the remaining commands and keep the scratch workspace out of your active ROS environment.

**Design question.** Which parts of your code would still work if you read a CSV file instead of a ROS message? Keep unit conversions in ordinary functions or libraries and let the node handle message delivery.

---

[Module contents](README.md) · [Course overview](../../README.md)
