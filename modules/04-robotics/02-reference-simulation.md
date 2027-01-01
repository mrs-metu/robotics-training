# 4.2 · Send a wheel command and watch the car stop

Drive the two-wheel car with **one message**. Predict how far it will travel before its command expires. You will then run the same C++ simulator with the FR3 arm and compare its measured pose with [the slider experiment](01-urdf-tf2-rviz.md).

![The two-wheel vehicle as it appears in the MuJoCo scene. The orange strip marks the front.](../../docs-assets/simulation/diff_drive.png)

*Follow the white stripe on one wheel and the orange strip on the body. A wheel can turn even when the body barely moves.*

## Build the five linked packages

Complete [Lesson 1.3](../01-environment/03-build-tools-and-python.md) and the [Jazzy installation](../01-environment/05-install-ros.md). Open a fresh Bash terminal for the build. Leave the Python virtual environment inactive.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Read [build_robots.sh](../../tools/build_robots.sh). It finds the C++ headers and shared library in the pinned MuJoCo wheel, checks the links and invokes `colcon build --symlink-install` from `~/ros_ws`. The ROS processes use compiled C++17. The wheel provides MuJoCo without a second installation of the engine.

Run the build. Wait until the prompt returns. This is an example of the final lines on a computer with username `ada`. Your time, paths and package order can differ.

```console
$ bash tools/build_robots.sh
…
Finished <<< mrs_sim [38.2s]
Summary: 5 packages finished [1min 23s]
…
Source this in every ROS terminal after the Jazzy underlay: /home/ada/ros_ws/install/local_setup.bash
```

Confirm that all five packages finished. If a package failed, address the first error before continuing. Rebuild after editing C++ or moving the clone or virtual environment.

## Prepare every run terminal

Use two new Ubuntu terminals, **A** and **B**. Work from `~/git/robotics_tutorials` in both. Jazzy already loads from `.bashrc`. In each terminal load the local packages once after the build.

```console
$ source ~/ros_ws/install/local_setup.bash
(no output)
```

Use one simulation at a time and keep hardware drivers disconnected. Check for other robots or command publishers on your network before moving anything. If you see unfamiliar nodes on the exercise topics, stop and resolve the overlap.

Ask ROS which executable it can start from the device package.

```console
$ ros2 pkg executables mrs_sim
mrs_sim simulator
```

Check the separate control package.

```console
$ ros2 pkg executables mrs_control
mrs_control controller
```

If a package is missing, check the source links with `colcon list` inside `~/ros_ws`. Then use `ros2 pkg prefix mrs_sim` to locate the installed simulator. Check the build summary, then verify that you loaded the workspace in this terminal.

## Move the car without a controller

**Terminal A.** Start the car with the MuJoCo viewer. Leave A running. For a headless test omit `viewer:=true`. Add `rviz:=true` if you also want the URDF view.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=diff_drive viewer:=true
…
[INFO] [simulator-1]: process started with pid [21]
[INFO] [robot_state_publisher-2]: process started with pid [23]
…
```

**Terminal B.** Check which nodes are active. The MuJoCo viewer runs inside the simulator. If the list is empty, wait a few seconds for discovery and repeat the check. There should be no controller on this graph.

```console
$ ros2 node list
/diff_drive/robot_state_publisher
/diff_drive/simulator
```

Check the simulator's inputs and outputs. Find `command` under subscribers and `joint_states` under publishers.

```console
$ ros2 node info /diff_drive/simulator
/diff_drive/simulator
  Subscribers:
    /diff_drive/command: sensor_msgs/msg/JointState
    …
  Publishers:
    /diff_drive/base_pose: geometry_msgs/msg/PoseStamped
    /diff_drive/command_fresh: std_msgs/msg/Bool
    /diff_drive/joint_states: sensor_msgs/msg/JointState
    …
```

Read one measurement. The two velocity entries correspond to the wheel names in the same order. Tiny values like `8.16e-18` are effectively zero rad/s.

```console
$ ros2 topic echo /diff_drive/joint_states --once
…
name:
- left_wheel_joint
- right_wheel_joint
…
velocity:
- 8.155195692669295e-18
- 8.079938059351967e-18
…
```

Check whether a valid command arrived in the last quarter of a second. We have sent none yet.

```console
$ ros2 topic echo /diff_drive/command_fresh --once
data: false
---
```

**Predict before sending.** Both wheels have radius 0.05 m. With a target of 4 rad/s, ideal forward speed is 0.20 m/s. The simulator cuts the velocity reference after 0.25 s. How far would the car travel if the wheels responded instantly?

**Terminal B** · Watch the car in A as you send one complete message. The order of the names is reversed. Each velocity belongs to the name at the same index.

```console
$ ros2 topic pub --once /diff_drive/command sensor_msgs/msg/JointState "{name: [right_wheel_joint, left_wheel_joint], velocity: [4.0, 4.0]}"
publisher: beginning loop
publishing #1: sensor_msgs.msg.JointState(…, name=['right_wheel_joint', 'left_wheel_joint'], position=[], velocity=[4.0, 4.0], effort=[])
```

The publisher exits after one packet. The simulator stays active in A. Check the resulting position in metres, particularly `x`.

```console
$ ros2 topic echo /diff_drive/base_pose --once
…
  frame_id: world
pose:
  position:
    x: 0.04874314017944142
    y: -6.975830753781649e-10
    z: 0.049882219152508275
…
```

The ideal displacement is **5 cm**. This run covered about 4.9 cm. Actual travel depends on acceleration, slip and coasting. A second packet would start from the new position. Why would a position motor behave differently?

Run [the port checks](../../tools/check_ports.py) in B with the controller still disabled. The script sends invalid test packets, then commands a short turn. Warnings about rejected commands in A are expected during this test.

```console
$ python3 tools/check_ports.py
PASS · rejected missing wheel
PASS · rejected missing value
PASS · rejected duplicate wheel
…
PASS · reordered names, left/right speeds -2.82, 2.82 rad/s
PASS · command expired after 260 ms
PASS · both measured speeds stayed within ±0.05 rad/s of zero
```

The timeout is checked inside the device. The test observes the next report over ROS, so the printed time can be a little longer than 250 ms. Stop the launch in **A** with **Ctrl+C**. Never publish directly to `command` while a controller owns that topic.

## Fetch the FR3, UR5e and Go1 scenes once

The [downloader](../../robots/mrs_models/fetch_models.py) fetches about 72 MiB of pinned XML, meshes and notices from MuJoCo Menagerie. It checks every file against a [manifest](../../robots/mrs_models/SHA256SUMS). The default cache is `~/.cache/mrs_models`. The two-wheel car works offline straight from the repository.

In B run the downloader. For a smaller download append one robot ID, such as `fr3`, to both commands in this section. Fetch the other models before the corresponding lessons.

```console
$ python3 robots/mrs_models/fetch_models.py
fr3: checking 39 files...
Verified /home/ada/.cache/mrs_models/fr3/scene.xml
ur5e: checking 23 files...
Verified /home/ada/.cache/mrs_models/ur5e/scene.xml
go1: checking 8 files...
Verified /home/ada/.cache/mrs_models/go1/scene.xml
```

Verify the cache offline. The same confirmations should appear without a new download. The part before `.cache` is your home directory.

```console
$ python3 robots/mrs_models/fetch_models.py --check
fr3: checking 39 files...
Verified /home/ada/.cache/mrs_models/fr3/scene.xml
ur5e: checking 23 files...
Verified /home/ada/.cache/mrs_models/ur5e/scene.xml
go1: checking 8 files...
Verified /home/ada/.cache/mrs_models/go1/scene.xml
```

## Inspect the Franka Research 3

![Franka FR3 home pose rendered from the MuJoCo scene](../../docs-assets/simulation/fr3.png)

**Terminal A.** Start the arm. On a headless system omit `viewer:=true`. Keep A running while you inspect the joints in B.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=fr3 viewer:=true
…
[INFO] [simulator-1]: process started with pid [98]
[INFO] [robot_state_publisher-2]: process started with pid [100]
…
```

**Terminal B.** Read the seven joint angles in radians. Here is an example after the robot settles. Small differences in the last digits are normal.

```console
$ ros2 topic echo /fr3/joint_states --once
…
name:
- fr3_joint1
- fr3_joint2
- fr3_joint3
- fr3_joint4
- fr3_joint5
- fr3_joint6
- fr3_joint7
position:
- -5.160470237592437e-10
- 0.0058140682315071775
- -1.5641843518152369e-06
- -1.576241059370882
- -0.0004154651945226843
- 1.5699623909645177
- -0.7853001196057406
…
```

Use the same measurement as in Lesson 4.1. Stop the repeating output with **Ctrl+C** once you see the position.

```console
$ ros2 run tf2_ros tf2_echo base_link attachment_site
…
- Translation: [0.556, -0.000, 0.619]
…
```

The slider model held the tip at about 0.624 m. The simulation now includes gravity and compliant position servos. Record the difference in millimetres. You will use [Lesson 4.6](06-single-joint-physics.md) to explain the joint error.

Compare the list with [fr3.yaml](../../robots/mrs_models/fr3.yaml). Identify the joint that must stay negative and the one that must stay positive. A seven-zero reset vector violates both limits. Locate these bounds in the downloaded MJCF.

Open [the model lab](../../robots/mrs_models/README.md) to compare all three sets of home coordinates with tf2. The exact reset pose is sampled before gravity, friction and actuator response change it. Stop the controller-free launch in A with **Ctrl+C** before continuing.

---

[Module contents](README.md) · [Course overview](../../README.md)
