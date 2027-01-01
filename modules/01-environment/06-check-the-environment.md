# 1.6 · Check the environment from fresh terminals

Can a C++ program send a message that a Python program receives? You will run both programs, see their replies and stop one while the other is still running. Then you will check the tools used for plotting, images and simulation. You do not need a physical robot or a camera.

## 1 · Prepare each ROS terminal

Use this section whenever a later lesson asks for a **prepared ROS terminal**. Open three Ubuntu Bash terminals. In VS Code choose **Terminal → New Terminal**, then use the split terminal button to create additional panes. Call them **A**, **B** and **C**. For Docker, keep them all in the same development container.

Work through this section in A. Then repeat it in B and C. Each shell remembers its own settings.

Start by locating Python.

```console
$ command -v python3
/usr/bin/python3
```

**Only if the active path contains `.venv/bin/`**, leave the virtual environment, then check the path again. If you are already using Ubuntu's interpreter, skip this step.

```console
$ deactivate
(no output)
```

Set the course folder name for this window.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Enter that folder.

```console
$ cd "$LAB"
(no output)
```

Load the ROS software paths into this shell. If ROS already works because you have added this setup to `.bashrc`, check the release below.

```console
$ source /opt/ros/jazzy/setup.bash
(no output)
```

Keep automatic discovery local to this computer. **Discovery** is the way separate ROS programs find one another.

```console
$ export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
(no output)
```

Give the practice programs the same **domain ID**, a number that groups the programs that should communicate. Keep other experiments and hardware drivers off this practice domain.

```console
$ export ROS_DOMAIN_ID=46
(no output)
```

Before opening any programs, check the three settings together. Every pane should show the same line. If a word is missing, go back to the corresponding setup step in that pane.

```console
$ echo "$ROS_DISTRO $ROS_AUTOMATIC_DISCOVERY_RANGE $ROS_DOMAIN_ID"
jazzy LOCALHOST 46
```

## 2 · Send one message at a time

A **node** is a participant in a ROS system. In this example you will run each node as a separate program. The first will send messages. The second will listen for them on a named channel called a **topic**.

**Terminal A** — Start the C++ sender. Read `ros2 run` as “start a program”, `demo_nodes_cpp` as the name of the package and `talker` as the program inside that package.

```console
$ ros2 run demo_nodes_cpp talker
[INFO] […] [talker]: Publishing: 'Hello World: 0'
[INFO] […] [talker]: Publishing: 'Hello World: 1'
…
```

The omitted numbers in brackets are timestamps. The final number increases as messages are sent. **Leave A running.** There is no new prompt because the program still owns this terminal.

**Terminal B** — Start the Python receiver. Will its first number be zero, or will it join the count already running in A?

```console
$ ros2 run demo_nodes_py listener
[INFO] […] [listener]: I heard: [Hello World: 8]
[INFO] […] [listener]: I heard: [Hello World: 9]
…
```

Find a number that appears in both windows. B can start at a later number because it hears messages sent after it connects. Leave B running too.

**Terminal C** — Inspect the connection while both programs are active. The slash at the start of `/chatter` is part of the ROS topic name.

```console
$ ros2 topic info /chatter
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

A **publisher** sends messages. A **subscription** receives them. Here the messages contain text. If a count is zero, wait a few seconds and try the same command again. Check that all three windows have the same settings.

**Try a prediction.** In B press **Ctrl+C** once. Notice that A continues printing. In C repeat the inspection after a few seconds.

```console
$ ros2 topic info /chatter
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 0
```

In B press **↑** to recall the listener command, then press Enter to restart it. Compare the counter in A and B. Keep them running for the next step.

## 3 · See the connection

In C open the ROS graph tool. A graph is a drawing of the programs and the connections between them. The two words after `run` happen to be identical here because the program and its package share a name.

```console
$ ros2 run rqt_graph rqt_graph
(running silently)
```

A window should open. Some systems also print messages as it starts. For Docker, look on the Ubuntu desktop forwarded to local port **6080**. In the graph, find `/talker` and `/listener`. Use the refresh button and choose a view showing nodes and topics if `/chatter` is hidden. Decide which direction the message travels.

Close the graph window to recover the prompt in C. Stop the listener in B and the talker in A with **Ctrl+C**. In C check that the two programs have disappeared. Other tools you have left open may still appear.

```console
$ ros2 node list
(no output)
```

## 4 · Check graphics and images

Stay in C. Run the next two commands separately, closing each window before starting the next.

**RViz** displays a robot and its measurements. Expect a window with a grid or an empty scene. A warning about a missing frame can occur because we have yet to load a robot. Graphics information varies by computer.

```console
$ rviz2
…
[INFO] […] [rviz2]: OpenGl version: …
```

**Qt Designer** lets you build a window from buttons and other controls. You are supplying its full path. Look for a new form dialog. A quiet terminal is normal while the window is open.

```console
$ /usr/lib/qt5/bin/designer
(running silently)
```

Open the short [image test](../../tools/check_image.py). Find the comment that names the red pixel. The test creates an image three pixels wide and two pixels high. It changes the image into a ROS message, converts it back and compares every pixel. It also loads the libraries needed for graphical panels.

```console
$ /usr/bin/python3 tools/check_image.py
ROS, rqt and Qt imports passed
OpenCV 4.6.0
ROS image: 3 x 2 pixels, bgr8
All pixels matched
```

Your OpenCV version may differ. `bgr8` gives the channel order **blue, green, red** with eight bits per channel. If you see `ModuleNotFoundError`, check the Python path and ROS setup in C first.

List the programs installed by the USB camera package. You can do this without connecting a camera.

```console
$ ros2 pkg executables usb_cam
usb_cam usb_cam_node_exe
```

Ask ROS which ways of sending images are available. Look for both the original data (`raw`) and a compressed format. Additional options are fine.

```console
$ ros2 run image_transport list_transports
Declared transports:
image_transport/compressed
…
image_transport/raw
…
```

**Optional physical camera check.** If you have a webcam, ask Ubuntu which video devices it can see. Your device name and numbers may differ. In Docker a camera connected to the host can require [separate device access](https://docs.docker.com/reference/cli/docker/container/run/#device). The course also provides a simulated source.

```console
$ v4l2-ctl --list-devices
Integrated Camera (usb-…):
    /dev/video0
    /dev/video1
```

## 5 · Check the robot software

Use `readlink -f` to follow a workspace link all the way to the folder it points to. The final two folders should be `robots/mrs_sim`. Docker may show the mounted path under `/workspaces/`.

```console
$ readlink -f ~/ros_ws/src/mrs_sim
/home/ada/git/robotics-training/robots/mrs_sim
```

Inspect a ROS message that describes how coordinate frames relate to one another. You will use these frames in Module 4. For now, check that ROS recognises the message and prints its fields.

```console
$ ros2 interface show tf2_msgs/msg/TFMessage
geometry_msgs/TransformStamped[] transforms
    std_msgs/Header header
…
```

Check that the program which calculates frame positions is installed.

```console
$ ros2 pkg executables robot_state_publisher
robot_state_publisher robot_state_publisher
```

The last experiment uses the [two-wheel car](../../robots/mrs_models/diff_drive.xml) included in the repository. Open its XML file and locate `timestep`. This is how much simulated time advances in one step. Predict the result before running [the car test](../../tools/check_car.py).

```console
$ .venv/bin/python tools/check_car.py
MuJoCo 3.3.7
2 actuators
Elapsed simulation time: 0.002 s
```

An **actuator** here drives a wheel. The test takes a single physics step and exits without opening a window. It calls the interpreter in `.venv` by its path. It leaves the shell's active Python unchanged. Verify that claim.

```console
$ command -v python3
/usr/bin/python3
```

If the car test reports missing files, check that C is in the course folder and revisit [the project environment](03-build-tools-and-python.md). In [Lesson 4.2](../04-robotics/02-reference-simulation.md), the C++ simulator will run continuously and a separate controller will send its commands.

**Try without the page.** Reopen two terminals. Start the talker and listener, show a matching number, then stop both cleanly. Explain why another terminal might fail to find `ros2` even while those programs run.

**References** · [Jazzy talker and listener](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html#try-some-examples) · [Local discovery](https://docs.ros.org/en/jazzy/Tutorials/Advanced/Improved-Dynamic-Discovery.html) · [USB camera](https://index.ros.org/p/usb_cam/#jazzy)

---

[Module contents](README.md) · [Course overview](../../README.md)
