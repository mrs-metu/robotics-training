# 1.5 · Install ROS 2 Jazzy Desktop Full and the lab tools

At the end of [Lesson 1.4](04-ros-package-source.md), Ubuntu could find ROS 2. Here you will install it, make it visible to a terminal and check the five packages you linked to your ROS workspace.

Start a fresh Ubuntu Bash terminal. For Docker, use the course container. Keep the project virtual environment inactive. Run each command only after the previous step has succeeded.

## 1 · Check the available space

Go to the repository you cloned.

```console
$ cd ~/git/robotics-training
(no output)
```

`df` reports disk space. `-h` requests readable units. The final `/` asks about the filesystem that holds the Ubuntu installation.

```console
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/nvme0n1p3  110G   28G   77G  27% /
```

Find the **Avail** column. The numbers above are examples. Docker may show `overlay` as the filesystem. Remember the available space so you can compare it with APT's estimate before installing.

Refresh the package lists.

```console
$ sudo apt update
…
Reading package lists... Done
…
```

Ubuntu recommends bringing existing packages up to date before adding ROS. This step can update software across the Ubuntu system. Read the proposed changes. If you are on a managed computer, follow its update policy.

```console
$ sudo apt upgrade
…
Do you want to continue? [Y/n]
```

Enter `y` to accept or `n` to cancel. If APT reports nothing to upgrade, continue. If Ubuntu requests a restart, do that first, reopen Ubuntu Bash and repeat the first `cd` step above.

## 2 · Read the package list before installing

[Desktop Full](https://index.ros.org/p/desktop_full/#jazzy) is a **metapackage**. Requesting this one name tells APT to install a collection, including ROS desktop tools, perception, simulation and Gazebo demos. Some tools used later in the course have separate packages. For example, the USB camera driver is called `ros-jazzy-usb-cam`.

Open [ros-packages.sh](../../tools/ros-packages.sh) in VS Code. The list has one name per line. Comments group the names by purpose. Find one from each row.

| Find this name | What you will use it for |
|---|---|
| `ros-dev-tools` | Prepare and build ROS projects. |
| `ros-jazzy-demo-nodes-cpp` | Run a program that sends example messages. |
| `ros-jazzy-rqt-plot` | Plot numbers as they arrive. |
| `ros-jazzy-cv-bridge` | Convert a ROS camera message into an image that OpenCV can process. |
| `ros-jazzy-robot-state-publisher` | Calculate where robot parts are from a model and joint measurements. |

The script passes all 53 names to APT. At the bottom, find the two actions. **preview** uses `apt-get --simulate install` to check the plan without installing anything. **install** uses `sudo apt install` and lets APT ask for confirmation. You can run these from the course folder as your ordinary user.

## 3 · Preview, then install

Try the preview. It can print hundreds of lines because packages depend on other packages. Your count will be different if some are already installed.

```console
$ bash tools/ros-packages.sh preview
Checking 53 package names. No changes will be made.
Reading package lists... Done
…
The following NEW packages will be installed:
…
```

**Stop if the preview fails.** If you see `Unable to locate package`, check the exact name. For example, inspect the APT entry for the robot state publisher.

```console
$ apt-cache policy ros-jazzy-robot-state-publisher
ros-jazzy-robot-state-publisher:
  Installed: (none)
  Candidate: 3.3.…
…
```

A missing candidate means you should revisit the software sources in [Lesson 1.4](04-ros-package-source.md). For unmet dependencies, check the Ubuntu update groups there too. Keep the package list intact. Mixing ROS releases or installing a similarly named Python package can leave a broken system.

When the preview succeeds, ask APT to install the list.

```console
$ bash tools/ros-packages.sh install
Requesting 53 packages from APT.
…
After this operation, … of additional disk space will be used.
Do you want to continue? [Y/n]
```

Read the disk space estimate and check for unexpected removals. If the plan looks right, enter `y` and press Enter. Leave this window open until downloads and configuration finish. If all packages are already installed, APT can return directly to the prompt.

## 4 · Connect this shell to ROS 2

Find the file installed by ROS. A setup file is a script that adjusts the shell's search paths.

```console
$ ls /opt/ros/jazzy/setup.bash
/opt/ros/jazzy/setup.bash
```

Use `source` to apply those changes to the **current shell**. A newly opened shell has its own settings, so you will repeat this step in new ROS terminals.

```console
$ source /opt/ros/jazzy/setup.bash
(no output)
```

Check that the shell now knows which release you selected.

```console
$ echo "$ROS_DISTRO"
jazzy
```

Locate the command you will use to run ROS programs.

```console
$ command -v ros2
/opt/ros/jazzy/bin/ros2
```

APT used a name with hyphens. Inside ROS the same package has a shorter name with underscores. Ask ROS for the folder where `robot_state_publisher` was installed.

```console
$ ros2 pkg prefix --share robot_state_publisher
/opt/ros/jazzy/share/robot_state_publisher
```

## 5 · Check the workspace

A **dependency** is something a program needs in order to build or run. Each ROS package describes these requirements in `package.xml`. The `rosdep` tool reads those files and finds the corresponding Ubuntu packages.

First check if this Ubuntu installation already has a rosdep configuration. A missing file is expected the first time.

```console
$ ls /etc/ros/rosdep/sources.list.d/20-default.list
ls: cannot access '/etc/ros/rosdep/sources.list.d/20-default.list': No such file or directory
```

**Only if the file is missing**, create the default configuration once. If the first command printed a path instead, skip this initialization. An existing file can be reused.

```console
$ sudo rosdep init
Wrote /etc/ros/rosdep/sources.list.d/20-default.list
…
```

Download the dependency information for Jazzy as your ordinary user. This writes a cache under your own home folder.

```console
$ rosdep update --rosdistro jazzy
…
updated cache in /home/ada/.ros/rosdep/sources.cache
```

Move to your ROS workspace. The links in its `src` folder point back to files in the Git clone.

```console
$ cd ~/ros_ws
(no output)
```

Ask the build tool `colcon` to report which source packages it can see. It can read the files before anything has been compiled.

```console
$ colcon list --names-only
mrs_control
mrs_models
mrs_reader
mrs_sim
mrs_source
```

**If any are missing**, check the links from the earlier workspace lesson. You can restore missing links from any folder with the following helper. It stops if an existing path points somewhere else. Diagnose that path before making changes.

```console
$ bash ~/git/robotics-training/tools/git/link_workspace.sh
…
/home/ada/ros_ws/src/mrs_sim -> ../../git/robotics-training/robots/mrs_sim
…
```

Once all five names appear, let `rosdep` install any remaining dependencies. `--from-paths src` tells it where to read the package descriptions. `--ignore-src` skips dependencies that are already present as source in the workspace. If APT asks to install anything, review its proposal as before.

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

**Check your understanding.** Point to one file in the Git checkout and its link under `~/ros_ws/src`. Explain how `colcon` found that package even though you have yet to build it. In [Lesson 1.6](06-check-the-environment.md) you will run two programs that Ubuntu installed for you.

**References** · [Jazzy installation](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) · [colcon](https://colcon.readthedocs.io/en/released/user/quick-start.html) · [rosdep](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Rosdep.html)

---

[Module contents](README.md) · [Course overview](../../README.md)
