# 4.1 · Trace a moving joint from URDF to RViz

Use a one-joint arm to learn how a frame moves. Then apply the same reasoning to a Franka FR3, a Universal Robots UR5e, a Unitree Go1 and a two-wheel car. The module ends with a controller change that you can verify from the terminal.

## Follow a joint through the system

Use Ubuntu 24.04 and the installation from Module 1. Open two terminals named **A** and **B**. A will run the robot model and its windows. B will inspect it while A is busy. Leave the Python virtual environment inactive. Repeat the setup below in **both** terminals.

First give your course folder a short name. This command sets a variable in the current shell.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Load the ROS 2 tools into this terminal.

```console
$ source /opt/ros/jazzy/setup.bash
(no output)
```

Keep discovery on this computer. Use a simulation-only domain with hardware drivers disconnected.

```console
$ export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
(no output)
```

Choose the same domain number in both terminals so the nodes can find each other.

```console
$ export ROS_DOMAIN_ID=46
(no output)
```

**Terminal A.** Start the movable robot from the URDF tutorial. The launch command opens RViz and a joint slider window. The terminal stays busy while they run. The process numbers and startup order can vary. An ellipsis (`…`) marks parts of a longer reply that we left out.

```console
$ ros2 launch urdf_tutorial display.launch.py model:=urdf/06-flexible.urdf
…
[INFO] [robot_state_publisher-1]: process started with pid [218]
[INFO] [joint_state_publisher_gui-2]: process started with pid [220]
[INFO] [rviz2-3]: process started with pid [222]
…
```

**Terminal B.** Read a single measurement. The `--once` option brings back the prompt after one message. Here are the first two wheel joints with both sliders at zero.

```console
$ ros2 topic echo /joint_states --once
…
name:
- right_front_wheel_joint
- right_back_wheel_joint
…
position:
- 0.0
- 0.0
…
```

Move the `right_front_wheel_joint` slider to about 0.50 rad. In B press **↑** and **Enter** to take another sample.

```console
$ ros2 topic echo /joint_states --once
…
name:
- right_front_wheel_joint
- right_back_wheel_joint
…
position:
- 0.5
- 0.0
…
```

Which entry in `name` corresponds to the changed value in `position`? Enable **RobotModel** and **TF** in RViz. The slider supplies an angle. The `robot_state_publisher` node uses this angle and the robot description to calculate frame transforms. RViz draws the result. You have specified a configuration without simulating a motor.

## Build a one-joint arm

In A press **Ctrl+C** to stop the tutorial launch. Wait for the prompt. Open [arm.urdf](../../examples/robotics/arm.urdf). Identify the base, the moving link, the revolute joint and the fixed tip frame. Draw the 0.20 m link at zero angle before opening it in RViz.

**Terminal A.** Load the arm from your course folder. Keep A running.

```console
$ ros2 launch urdf_tutorial display.launch.py model:="$LAB/examples/robotics/arm.urdf"
…
[INFO] [robot_state_publisher-1]: process started with pid [240]
[INFO] [joint_state_publisher_gui-2]: process started with pid [242]
[INFO] [rviz2-3]: process started with pid [244]
…
```

Set **Fixed Frame** in RViz to `base_link`. Set the `joint1` slider to zero.

**Terminal B.** Use tf2 to report the position of the tip relative to the base. The three translation entries are x, y and z in metres. A brief message about waiting for a transform is normal during startup.

```console
$ ros2 run tf2_ros tf2_echo base_link tip
…
- Translation: [0.200, 0.000, 0.000]
…
```

This command keeps printing. Move the slider to its positive end and watch the next translation.

| Joint angle | Expected tip translation in metres |
|---|---|
| 0 rad | Approximately [0.20, 0, 0] |
| +1.57 rad | Approximately [0, 0.20, 0] |

![Three poses of the 0.20 m arm. At 45 degrees the tip is 0.141 m from each axis.](../../docs-assets/simulation/arm-transform.png)

*Top view drawn to scale from the URDF. The visual centre lies halfway along the link. The orange point marks the origin of the tip frame. Set the slider near 0.785 rad and compare the tf2 translation with the 45° prediction.*

Stop the repeating display in B with **Ctrl+C**, then stop the launch in A the same way.

**Try a change.** Lengthen the link to 0.30 m. Update the box length, its visual centre and the fixed transform to the tip. Restart the launch and check both poses. If the box moves but the tip frame stays in the old location, which description did you miss?

**Build independently.** Add a second moving joint at the first link's distal end and attach the tip to the new link. Predict a pose, test it with tf2 and explain any discrepancy. This URDF is a visual model. The next lesson uses a separate simulated robot.

---

[Module contents](README.md) · [Course overview](../../README.md)
