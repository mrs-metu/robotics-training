# 3.1.1 · Link your Git projects to a ROS workspace

Imagine changing a line of C++ in your course folder and seeing the old behaviour when you run the robot. One possible cause is that you edited one copy and built another. We will keep one source file and give the build tools a route to it.

## Two locations, one set of files

Start with the `src` folder you created in [Lesson 3.1](01-workspace.md). In the build terminal, keep only the base Jazzy installation loaded.

| Location | Role |
|---|---|
| `~/git/robotics_tutorials` | The project you edit and record with Git |
| `~/git/robotics_tutorials/examples/ros2_ws/src/mrs_source` | The real package folder for the encoder program |
| `~/ros_ws/src/mrs_source` | A link that points to that same folder |
| `~/ros_ws/build`, `install` and `log` | Folders created later by the build tools |

A **symbolic link** is a small entry that points to a file or folder somewhere else. Opening the link takes you to the original. Docker users have already encountered one between their Ubuntu home and the shared project.

## Find one real package

Start at the course root.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

```console
$ ls -1 examples/ros2_ws/src/mrs_source
CMakeLists.txt
package.xml
src
```

The folder named `src` inside this package contains its source code. The `src` in `~/ros_ws` will hold links to **whole packages**.

## Make your first link by hand

Inspect the destination first. In a new workspace this is empty. If `mrs_source` already exists, skip the next creation command and inspect it with `readlink`.

```console
$ ls -1 ~/ros_ws/src
(no output)
```

Read the command from left to right. `ln` makes a link. The option `-s` chooses a symbolic link. `-r` stores a path relative to the link. `-T` treats the last argument as the exact name to create. The **existing folder comes first**, the **new name comes last**. Run this from the course root.

```console
$ ln -srT examples/ros2_ws/src/mrs_source ~/ros_ws/src/mrs_source
(no output)
```

Where does the arrow point? `readlink` prints the stored path. Read it starting from the folder containing the link, `~/ros_ws/src`. The first `..` moves up to `ros_ws` and the second takes you home.

```console
$ readlink ~/ros_ws/src/mrs_source
../../git/robotics_tutorials/examples/ros2_ws/src/mrs_source
```

On Docker the route may go through `/workspaces`. `-f` follows the link to its final address.

```console
$ readlink -f ~/ros_ws/src/mrs_source
/home/ada/git/robotics_tutorials/examples/ros2_ws/src/mrs_source
```

List the package through the link. Compare the three names with the original folder.

```console
$ ls -1 ~/ros_ws/src/mrs_source/
CMakeLists.txt
package.xml
src
```

## Link the other four packages

Open the [workspace script](../../tools/git/link_workspace.sh). Find the five package names and the `ln -srT` line. It checks the destinations before creating links and leaves existing correct links in place.

```console
$ bash tools/git/link_workspace.sh
/home/ada/ros_ws/src/mrs_source -> ../../git/robotics_tutorials/examples/ros2_ws/src/mrs_source
/home/ada/ros_ws/src/mrs_reader -> ../../git/robotics_tutorials/examples/ros2_ws/src/mrs_reader
/home/ada/ros_ws/src/mrs_models -> ../../git/robotics_tutorials/robots/mrs_models
/home/ada/ros_ws/src/mrs_sim -> ../../git/robotics_tutorials/robots/mrs_sim
/home/ada/ros_ws/src/mrs_control -> ../../git/robotics_tutorials/robots/mrs_control
```

Check which links now appear in the workspace.

```console
$ ls -1 ~/ros_ws/src
mrs_control
mrs_models
mrs_reader
mrs_sim
mrs_source
```

If a destination points somewhere else, stop and inspect both paths. Keep existing work intact. A separate workspace is possible by passing another destination to the helper and using it consistently in later lessons.

**Your turn.** Predict the final address of `mrs_control`. Use `readlink -f` to check. If you change branches in Git, which version will the links show?

## Check what colcon can see

Return to the workspace root.

```console
$ cd ~/ros_ws
(no output)
```

Ask `colcon` to look for source packages. Each row shows a package name, a path and the build type. Check that the only Python row belongs to the reader.

```console
$ colcon list
mrs_control   src/mrs_control   (ros.ament_cmake)
mrs_models    src/mrs_models    (ros.ament_cmake)
mrs_reader    src/mrs_reader    (ros.ament_python)
mrs_sim       src/mrs_sim       (ros.ament_cmake)
mrs_source    src/mrs_source    (ros.ament_cmake)
```

This module uses `mrs_source` and `mrs_reader`. Module 4 uses the other three. If a row is missing, check the destination with `readlink -f` and look for `package.xml` there. Return to the course root before repeating the linking step.

Can ROS also find the reader's installed program? Try it with only the base installation loaded.

```console
$ ros2 pkg prefix mrs_reader
Package not found
```

That answer is expected. `colcon list` can see the source files. `ros2 pkg prefix` searches installed packages visible to this shell. You will compare this result with the one after installation in [Lesson 3.4](04-build-and-debug.md).

## Check the dependencies

You set up `rosdep` in [Lesson 1.5](../01-environment/05-install-ros.md). It reads the dependencies in each package's manifest and looks up the Ubuntu packages that provide them. Stay in `~/ros_ws`. Once all five names appear, let `rosdep` install any remaining dependencies. `--from-paths src` tells it where to read the package descriptions. `--ignore-src` skips dependencies that are already present as source in the workspace. If APT asks to install anything, review its proposal as before.

```console
$ rosdep install --from-paths src --ignore-src --rosdistro jazzy
…
#All required rosdeps installed successfully
```

The line starting with `#` is output from rosdep. Now check the result independently.

```console
$ rosdep check --from-paths src --ignore-src --rosdistro jazzy
All system dependencies have been satisfied
```

If the dependency list is out of date, repeat the `rosdep update` step in [Lesson 1.5](../01-environment/05-install-ros.md) and try again. After rebuilding a Docker container, check the Jazzy installation first, then recreate the workspace and links inside the new container.

**Check your understanding.** Show the same package through its Git path and its workspace link. Explain why it appears in `colcon list` before you can start its program. Next, [generate two empty packages](01b-create-packages.md) and compare their files with the course versions.

[GNU documentation on symbolic links](https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html) · [colcon](https://colcon.readthedocs.io/en/released/user/quick-start.html) · [Jazzy rosdep guide](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Rosdep.html)

---

[Module contents](README.md) · [Course overview](../../README.md)
