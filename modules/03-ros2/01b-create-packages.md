# 3.1.2 · Create your own ROS 2 packages

What would you need to write if the lab had given you an empty folder? Compare the [two linked packages](01a-workspace-links.md) with the files ROS can generate for you.

## Find the key files

Open these files in the course checkout. Use the table to predict which ones will appear when you create a new package.

| File or folder | What to look for |
|---|---|
| [mrs_source/package.xml](../../examples/ros2_ws/src/mrs_source/package.xml) | Package name, version, build system and dependencies. |
| [mrs_source/CMakeLists.txt](../../examples/ros2_ws/src/mrs_source/CMakeLists.txt) | C++ target, build requirements and installation path. |
| [mrs_reader/setup.py](../../examples/ros2_ws/src/mrs_reader/setup.py) and [setup.cfg](../../examples/ros2_ws/src/mrs_reader/setup.cfg) | Python executable, resource files and script destinations. |
| [launch](../../examples/ros2_ws/src/mrs_reader/launch) and [config](../../examples/ros2_ws/src/mrs_reader/config) | Nodes to start and settings to load. |

## Create a separate practice workspace

Make two empty starter packages to compare with the completed examples. They will have the same names as the originals. Give them their own **practice workspace** inside the Git checkout so colcon never sees two packages with the same name in `~/ros_ws/src`.

Go back to the course root and check your exercise branch.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

```console
$ git branch --show-current
exercise/ada
```

If you see `main`, return to [the exercise branch instructions](../01-environment/02a-clone-the-course.md). Make a separate practice workspace for your starter packages. Use a fresh name if you have already tried this exercise.

```console
$ mkdir -p exercises/ros2-practice/src
(no output)
```

```console
$ cd exercises/ros2-practice/src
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
$ cd ..
(no output)
```

Predict the number of rows this time.

```console
$ colcon list
mrs_reader   src/mrs_reader   (ros.ament_python)
mrs_source   src/mrs_source   (ros.ament_cmake)
```

Compare the starter packages with the examples in Lessons 3.2, 3.3 and 3.5. Recreate the missing pieces here. Return to the course root to see what Git found.

```console
$ cd ../..
(no output)
```

```console
$ git status -sb
## exercise/ada
?? exercises/ros2-practice/
```

If this is your first exercise Git may show the entire `exercises/` folder instead. When ready, [review and commit](../01-environment/02d-first-exercise.md) just your practice source files on your exercise branch.

Return to the main workspace for the remaining commands. Leave the practice workspace out of your running ROS environment.

```console
$ cd ~/ros_ws
(no output)
```

**Design question.** Which parts of your code would still work if you read a CSV file instead of a ROS message? Keep unit conversions in ordinary functions or libraries and let the node handle message delivery.

---

[Module contents](README.md) · [Course overview](../../README.md)
