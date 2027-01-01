# 1.6 · Check the environment from fresh terminals

Use this page whenever a lesson asks for a **prepared ROS terminal**. Open three new Bash terminals at the course root. Use the same Ubuntu installation or development container for all three. If VS Code activates `.venv`, run `deactivate` first.

## Prepare each terminal

```bash
export LAB="$HOME/git/robotics-training"
cd "$LAB"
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

## Check the linked packages and MuJoCo

Check the two teaching nodes and three robotics packages in the workspace. Locate the transform message and the installed state publisher. These commands work before you compile any lab packages.

```bash
cd "$HOME/ros_ws"
colcon list --names-only
readlink -f src/mrs_sim
ros2 interface show tf2_msgs/msg/TFMessage
ros2 pkg executables robot_state_publisher
```

Use the virtual environment's interpreter for one **headless model check**. This loads the bundled differential-drive car, takes one physics step and exits. No viewer, ROS node, controller or model download is needed.

```bash
"$LAB/.venv/bin/python" - "$LAB/robots/mrs_models/diff_drive.xml" <<'PY'
import sys
import mujoco

model = mujoco.MjModel.from_xml_path(sys.argv[1])
state = mujoco.MjData(model)
mujoco.mj_step(model, state)
assert model.nu == 2 and state.time > 0
print(mujoco.__version__, model.nu, state.time)
PY
cd "$LAB"
```

Expect two actuators and a positive elapsed time in seconds. Locate the timestep in [diff_drive.xml](../../robots/mrs_models/diff_drive.xml). In [Lesson 4.2](../04-robotics/02-reference-simulation.md), you will build the C++ simulator and inspect its ROS interface. The controller runs in a separate process.

## Diagnose one failure

| Symptom | First check |
|---|---|
| A package or executable is missing | Check `echo "$ROS_DISTRO"` and `ros2 pkg prefix PACKAGE_NAME` with the actual ROS package name. Revisit [Lesson 1.5](05-install-ros.md) for any missing APT package. |
| The listener is silent | Compare both domain IDs, discovery settings and container identities. Check `ros2 node list` after a few seconds. |
| The Python imports fail | Check `command -v python3`. Open a fresh terminal, deactivate the virtual environment and source Jazzy again. |
| Windows fail to appear | Inspect `echo "$DISPLAY"` and `glxinfo -B`. Check the container desktop if applicable. |
| A linked package is missing | Inspect `ls -l ~/ros_ws/src` and rerun `bash "$LAB/tools/git/link_workspace.sh"`. Check the active Git branch. |
| MuJoCo fails before stepping | Check `"$LAB/.venv/bin/python" -m pip show mujoco`, the model path and the first error. Revisit [Lesson 1.3](03-build-tools-and-python.md). |

**Independent check.** Restart the computer or container. Find the repository and Git history, reproduce communication from two fresh terminals and explain why a third shell might fail to find the same executable.

---

[Module contents](README.md) · [Course overview](../../README.md)
