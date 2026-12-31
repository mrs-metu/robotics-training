# 1.6 · Check the environment from fresh terminals

Use this page whenever a lesson asks for a **prepared ROS terminal**. Open three new Bash terminals at the course root. Use the same Ubuntu installation or development container for all three. If VS Code activates `.venv`, run `deactivate` first.

## Prepare each terminal

```bash
export LAB="$PWD"
source /opt/ros/jazzy/setup.bash
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_DOMAIN_ID=46
echo "$LAB"
echo "$ROS_DISTRO"
command -v python3 ros2 colcon rosdep
```

Check for the course directory, `jazzy` and `/usr/bin/python3`. Sourcing the setup file changes only the current shell. The [discovery settings](https://docs.ros.org/en/jazzy/Tutorials/Advanced/Improved-Dynamic-Discovery.html) keep this practice graph local. Keep hardware drivers and unrelated ROS experiments off this domain.

## Test communication and graphics

Follow the [Jazzy talker and listener example](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html#try-some-examples). Keep A and B running. Run each command in C separately and close each window before opening the next.

| Terminal | Command | Expected observation |
|---|---|---|
| A | `ros2 run demo_nodes_cpp talker` | A growing message counter. |
| B | `ros2 run demo_nodes_py listener` | Corresponding numbers from the C++ process. |
| C | `ros2 topic info /chatter --verbose` | One publisher and one subscriber before opening other tools. |
| C | `ros2 run rqt_graph rqt_graph` | A connection between the two nodes. |
| C | `rviz2` | A graphics window. There is no robot description yet. |
| C | `/usr/lib/qt5/bin/designer` | Qt Designer opens and offers a new form. |

Stop the two demos with Ctrl+C. If you use Docker, view the applications on the [container desktop](01-choose-a-platform.md).

## Check the plugin and image tools without a camera

Use terminal C. The following test converts a tiny OpenCV image to a ROS message and back. It also checks the Python plugin and Qt imports.

```bash
/usr/bin/python3 - <<'PY'
import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from python_qt_binding import loadUi
from rqt_gui_py.plugin import Plugin

image = np.zeros((2, 3, 3), dtype=np.uint8)
image[0, 0] = (0, 0, 255)
bridge = CvBridge()
msg = bridge.cv2_to_imgmsg(image, encoding="bgr8")
assert np.array_equal(image, bridge.imgmsg_to_cv2(msg, "bgr8"))
print("OpenCV", cv2.__version__, "| ROS image", msg.width, msg.height, msg.encoding)
PY
ros2 pkg executables usb_cam
ros2 run image_transport list_transports
```

Look for `3 2 bgr8`, `usb_cam_node_exe` and raw and compressed image transports. This verifies software availability. For a physical [USB camera](https://index.ros.org/p/usb_cam/#jazzy), `v4l2-ctl --list-devices` must also show a capture device inside your Ubuntu environment. A host webcam may need separate [Docker device access](https://docs.docker.com/reference/cli/docker/container/run/#device). You can complete the checks on this page without a webcam.

## Check the reference simulator

In A, verify that the [MuJoCo demo](https://index.ros.org/p/mujoco_ros2_control_demos/#jazzy) offers a `headless` argument, then start it without its viewer.

```bash
ros2 launch mujoco_ros2_control_demos 01_basic_robot.launch.py --show-args
ros2 launch mujoco_ros2_control_demos 01_basic_robot.launch.py headless:=true
```

In B, wait for startup to finish and inspect the simulated robot.

```bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
ros2 topic echo /joint_states --once
```

Look for an active `position_controller` and `joint_state_broadcaster`. Match the names `joint1` and `joint2` to their measured positions. Stop the simulator with Ctrl+C in A.

## Diagnose one failure

| Symptom | First check |
|---|---|
| A package or executable is missing | Check `echo "$ROS_DISTRO"` and `ros2 pkg prefix PACKAGE_NAME` with the actual ROS package name. Revisit [Lesson 1.5](05-install-ros.md) for any missing APT package. |
| The listener is silent | Compare both domain IDs, discovery settings and container identities. Check `ros2 node list` after a few seconds. |
| The Python imports fail | Check `command -v python3`. Open a fresh terminal, deactivate the virtual environment and source Jazzy again. |
| Windows fail to appear | Inspect `echo "$DISPLAY"` and `glxinfo -B`. Check the container desktop if applicable. |
| The demo launch file is missing | Run `ls "$(ros2 pkg prefix --share mujoco_ros2_control_demos)/launch"` and inspect the version with `apt-cache policy ros-jazzy-mujoco-ros2-control-demos`. |
| No controllers appear | Check the first error in A. Verify the demo, plugins, controllers and control CLI are installed, then repeat the test in B. |

**Independent check.** Restart the computer or container. Find the repository and Git history, reproduce communication from two fresh terminals and explain why a third shell might fail to find the same executable.

---

[Module contents](README.md) · [Course overview](../../README.md)
