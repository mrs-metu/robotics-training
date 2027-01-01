# 1.2e · Link your Git projects to a ROS workspace

Imagine changing a line of C++ in your course folder and seeing the old behaviour when you run the robot. One possible cause is that you edited one copy and built another. We will keep one source file and give the build tools a route to it.

## Two locations, one set of files

**ROS 2** is the software you will use to connect robot programs. A ROS **package** is a folder describing one piece of the system. A file called `package.xml` identifies it. A **workspace** is a separate folder where the build tools find packages, produce runnable programs and save logs.

| Location | Role |
|---|---|
| `~/git/robotics-training` | The project you edit and record with Git |
| `~/git/robotics-training/examples/ros2_ws/src/mrs_source` | The real package folder for the encoder program |
| `~/ros_ws/src/mrs_source` | A link that points to that same folder |
| `~/ros_ws/build`, `install` and `log` | Folders created later by the build tools |

A **symbolic link** is a small entry that points to a file or folder somewhere else. Opening the link takes you to the original. Docker users have already encountered one between their Ubuntu home and the shared project.

## Find one real package

Start in an Ubuntu Bash terminal. Give the course path its short name if it is not already set.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

```console
$ cd "$LAB"
(no output)
```

```console
$ ls -1 examples/ros2_ws/src/mrs_source
CMakeLists.txt
package.xml
src
```

The folder named `src` inside this package contains its source code. The next `src` you create will hold links to whole packages.

## Make your first link by hand

Create the workspace and its source folder. `-p` allows `mkdir` to create the parent if it is missing.

```console
$ mkdir -p ~/ros_ws/src
(no output)
```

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

Where does the arrow point? `readlink` prints the stored path. Read it starting from the folder containing the link, `~/ros_ws/src`.

```console
$ readlink ~/ros_ws/src/mrs_source
../../git/robotics-training/examples/ros2_ws/src/mrs_source
```

On Docker the route may go through `/workspaces`. `-f` follows the link to its final address.

```console
$ readlink -f ~/ros_ws/src/mrs_source
/home/ada/git/robotics-training/examples/ros2_ws/src/mrs_source
```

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
/home/ada/ros_ws/src/mrs_source -> ../../git/robotics-training/examples/ros2_ws/src/mrs_source
/home/ada/ros_ws/src/mrs_reader -> ../../git/robotics-training/examples/ros2_ws/src/mrs_reader
/home/ada/ros_ws/src/mrs_models -> ../../git/robotics-training/robots/mrs_models
/home/ada/ros_ws/src/mrs_sim -> ../../git/robotics-training/robots/mrs_sim
/home/ada/ros_ws/src/mrs_control -> ../../git/robotics-training/robots/mrs_control
```

```console
$ ls -1 ~/ros_ws/src
mrs_control
mrs_models
mrs_reader
mrs_sim
mrs_source
```

If a destination points somewhere else, stop and inspect both paths. Keep existing work intact. A separate workspace is possible by passing another destination to the helper and using it consistently in later lessons.

**Your turn.** Predict the final address of `mrs_control`. Use `readlink -f` to check. If you switch branches in the Git project, which version will the links show? You will build these packages after installing ROS 2.

[GNU documentation on symbolic links](https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html)

---

[Module contents](README.md) · [Course overview](../../README.md)
