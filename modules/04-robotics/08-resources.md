# 4.8 · Robotics references and search tasks

Start with a concrete discrepancy. The UR5e tool should be roughly 488 mm above the base at reset. In the live simulation you may see **480 mm**. Is 8 mm a mistake in the URDF, a different reference frame or a joint that has moved?

| UR5e in MuJoCo | UR5e in RViz |
|---|---|
| ![Detailed UR5e at the home pose](../../docs-assets/simulation/ur5e.png) | ![UR5e joint chain and orange tool marker in RViz](../../docs-assets/simulation/rviz-ur5e.png) |

*Locate the end flange on the left and its orange reference point on the right. The cameras look from different angles. Compare coordinates in the same frame.*

## Investigate the discrepancy

Use two [prepared terminals](02-reference-simulation.md#prepare-every-run-terminal). Stop the previous robot. In **A**, start the UR5e. Omit `rviz:=true` if you have no display.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=ur5e rviz:=true
…
[INFO] [simulator-1]: process started …
[INFO] [robot_state_publisher-2]: process started …
…
```

**B** · Read the measured transform. Stop the repeating output with **Ctrl+C**.

```console
$ ros2 run tf2_ros tf2_echo base_link attachment_site
…
- Translation: [-0.134, 0.493, 0.480]
…
```

Compare the [exact reset coordinates](../../robots/mrs_models/README.md#check-a-frame-in-rviz) with your reading. Then compare the measured joint angles with [the YAML home angles](../../robots/mrs_models/ur5e.yaml).

```console
$ ros2 topic echo /ur5e/joint_states --once
…
name:
- shoulder_pan_joint
- shoulder_lift_joint
- elbow_joint
…
position:
- -1.5708
- -1.5627
- 1.5787
…
```

The values above are rounded. If your sample shows the reset angles, wait for the arm to settle and repeat the command. Find `shoulder_lift_joint` and `elbow_joint` in [the URDF](../../robots/mrs_models/ur5e.urdf). Trace which links would move if the first changed by 0.008 rad. Read the actuator gains in the downloaded `ur5e.xml`. Use the [FR3 torque experiment](06-single-joint-physics.md) to explain why the measured angles can differ from the home references. Stop A.

## Find evidence in the manuals

Pick one task below. Save the exact section that answered it and a measurement or line of code that tests the answer on your robot.

| Task | Primary references |
|---|---|
| Compare a link's local coordinates with its pose in the world frame. | [ROS 2 Jazzy URDF](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html), [tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Introduction-To-Tf2.html) and [RViz](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/RViz/RViz-User-Guide/RViz-User-Guide.html) |
| Find the low-level actuators in each XML. Trace one motor to its ROS joint. | [Pinned model sources and licenses](../../robots/mrs_models/README.md) and [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) |
| Check when MuJoCo updates joint position, velocity and Cartesian quantities. | [MuJoCo simulation loop](https://mujoco.readthedocs.io/en/3.3.7/programming/simulation.html) and [API types](https://mujoco.readthedocs.io/en/3.3.7/APIreference/APItypes.html) |
| Explain position, velocity and effort array sizes. Find the fields used for a body twist. | [JointState](https://docs.ros.org/en/jazzy/p/sensor_msgs/msg/JointState.html) and [Twist](https://docs.ros.org/en/jazzy/p/geometry_msgs/msg/Twist.html) |
| Determine which node publishes a fixed transform. | [Jazzy robot state publisher](https://docs.ros.org/en/jazzy/p/robot_state_publisher/) |
| Identify the difference between a robot namespace and a frame name. | [ROS 2 launch](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Launch-Main.html) and [the course launch](../../robots/mrs_sim/robot.launch.py) |
| Compare how URDF and MJCF describe sensors and actuators. | [MuJoCo modeling guide](https://mujoco.readthedocs.io/en/3.3.7/modeling.html) and [XML reference](https://mujoco.readthedocs.io/en/3.3.7/XMLreference.html) |
| Explain the difference between `ctrl` and `qfrc_applied`. Check the installed MuJoCo version before using version-specific features. | [Python bindings](https://mujoco.readthedocs.io/en/3.3.7/python.html) and [simulation loop](https://mujoco.readthedocs.io/en/3.3.7/programming/simulation.html) |

---

[Module contents](README.md) · [Course overview](../../README.md)
