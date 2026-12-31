# 1.5 · Install ROS 2 Jazzy Desktop Full and the lab tools

Start a fresh Ubuntu Bash terminal at the course root. Keep `.venv` inactive. Complete [repository setup](04-ros-package-source.md) first, including the candidate check.

## What you will install

[Desktop Full](https://index.ros.org/p/desktop_full/#jazzy) includes Desktop, perception, simulation and Gazebo examples. Many optional ROS packages ship separately. The list below adds everything needed for these exercises, including the MuJoCo interface, camera driver and plugin development tools.

| Work | Official references |
|---|---|
| Build a workspace and resolve dependencies | [Jazzy installation](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) · [colcon](https://colcon.readthedocs.io/en/released/user/quick-start.html) · [rosdep](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Rosdep.html) |
| Inspect nodes and create a Python panel | [rqt Python plugins](https://index.ros.org/p/rqt_gui_py/#jazzy) · [Qt Designer tools](https://packages.ubuntu.com/noble/qttools5-dev-tools) |
| Capture, transport and process images | [usb_cam](https://index.ros.org/p/usb_cam/#jazzy) · [image_transport](https://index.ros.org/p/image_transport/#jazzy) · [cv_bridge](https://index.ros.org/p/cv_bridge/#jazzy) · [Ubuntu OpenCV](https://packages.ubuntu.com/noble/python3-opencv) |
| Display a robot and control simulated joints | [URDF tutorials](https://index.ros.org/p/urdf_tutorial/#jazzy) · [ros2_control](https://control.ros.org/jazzy/) · [MuJoCo demos](https://index.ros.org/p/mujoco_ros2_control_demos/#jazzy) |

## Install the course packages

Use the same Bash terminal for the next three blocks. Review the proposed updates and available disk space before confirming. The full installation includes large graphics and simulation libraries.

```bash
export LAB="$PWD"
sudo apt update
sudo apt upgrade
df -h /
```

Define the package list. The blank lines separate development, communication, graphical tools, imaging and simulation. APT handles dependencies and packages already installed.

```bash
course_packages=(
  ros-jazzy-desktop-full ros-dev-tools python3-colcon-common-extensions python3-rosdep
  ros-jazzy-ament-cmake ros-jazzy-rclcpp ros-jazzy-rclpy
  ros-jazzy-launch-ros ros-jazzy-ros2launch ros-jazzy-ament-index-python

  ros-jazzy-demo-nodes-cpp ros-jazzy-demo-nodes-py ros-jazzy-turtlesim
  ros-jazzy-std-msgs ros-jazzy-std-srvs ros-jazzy-sensor-msgs ros-jazzy-geometry-msgs
  ros-jazzy-rosbag2 ros-jazzy-rosbag2-storage-mcap ros-jazzy-rosbag2-storage-sqlite3

  ros-jazzy-rqt ros-jazzy-rqt-common-plugins ros-jazzy-rqt-graph ros-jazzy-rqt-plot
  ros-jazzy-rqt-image-view ros-jazzy-rqt-gui-py ros-jazzy-qt-gui ros-jazzy-python-qt-binding
  python3-pyqt5 python3-pyqt5.qtsvg python3-pyqtgraph qttools5-dev-tools pyqt5-dev-tools

  ros-jazzy-usb-cam ros-jazzy-image-tools ros-jazzy-image-view ros-jazzy-cv-bridge
  ros-jazzy-image-transport ros-jazzy-image-transport-plugins
  ros-jazzy-compressed-image-transport python3-opencv libopencv-dev v4l-utils

  ros-jazzy-rviz2 ros-jazzy-joint-state-publisher-gui ros-jazzy-robot-state-publisher
  ros-jazzy-urdf-tutorial ros-jazzy-xacro ros-jazzy-tf2-tools ros-jazzy-tf2-ros
  ros-jazzy-ros2-control ros-jazzy-ros2-controllers ros-jazzy-ros2controlcli
  ros-jazzy-mujoco-ros2-control ros-jazzy-mujoco-ros2-control-demos
  ros-jazzy-mujoco-ros2-control-plugins ros-jazzy-mujoco-ros2-control-msgs
)
```

Preview the entire installation first. The second command runs only if APT can resolve the list. Review the summary before accepting. If you opened a new terminal, define the array again.

```bash
apt-get --simulate install "${course_packages[@]}" &&
  sudo apt install "${course_packages[@]}"
```

If APT reports a missing package, leave it in the list. For example, inspect `apt-cache policy ros-jazzy-mujoco-ros2-control-demos` and compare your architecture with the status pages in [Lesson 1.4](04-ros-package-source.md). Check for outdated package lists, disabled Ubuntu suites or an incorrect release. If the binary is genuinely unavailable, record the exact package, architecture and error for the lab. Keep the affected exercise pending. Avoid mixing ROS distributions or substituting a pip package for a missing ROS integration.

## Resolve the workspace dependencies

[rosdep](https://github.com/ros-infrastructure/rosdep) reads the dependencies declared in each package's `package.xml`. Initialize the system source list once per Ubuntu installation or container. Run the update as your own user. Run the commands below after APT finishes successfully.

```bash
source /opt/ros/jazzy/setup.bash
command -v ros2 colcon rosdep
if [ ! -f /etc/ros/rosdep/sources.list.d/20-default.list ]; then
  sudo rosdep init
fi
rosdep update --rosdistro jazzy
cd "$LAB/examples/ros2_ws"
colcon list
rosdep install --from-paths src --ignore-src --rosdistro jazzy
rosdep check --from-paths src --ignore-src --rosdistro jazzy
cd "$LAB"
```

Expect the supplied packages in `colcon list` and a successful dependency check. `--ignore-src` tells rosdep that packages in this workspace will be built locally. Repeat the dependency check whenever you add a package. Standalone examples outside `src/` still need the system packages above.

**Check yourself.** Find the ROS package corresponding to the APT name `ros-jazzy-mujoco-ros2-control-demos` with `ros2 pkg prefix --share mujoco_ros2_control_demos`. Inspect its `launch/` folder, then try the [fresh-terminal checks](06-check-the-environment.md).

---

[Module contents](README.md) · [Course overview](../../README.md)
