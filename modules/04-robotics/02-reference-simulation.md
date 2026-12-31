# 4.2 · Inspect and command the reference simulation

Stop the URDF launch and tf2 monitor. Use fresh ROS terminals configured as in Section 4.1. The installed MuJoCo demo has its own geometry, joints and controllers. Discover them from the running graph and the installed files.

![MuJoCo model with a red upper arm, a blue forearm and an open two-finger gripper](../../docs-assets/simulation/two-joint.png)

*The [reference model](https://index.ros.org/p/mujoco_ros2_control_demos/#jazzy) rendered in MuJoCo 3.3.7 at the prescribed joint angles [0.5, −0.5] rad. The camera and colors are adjusted for clarity. Read the actual response to this command from `/joint_states`.*

## Terminal A · Start the simulator

```bash
ros2 launch mujoco_ros2_control_demos 01_basic_robot.launch.py
```

Append `headless:=true` to run without a viewer. If a window fails to open, try this mode before investigating graphics drivers.

## Terminal B · Identify the interface

```bash
ros2 control list_controllers
ros2 control list_hardware_interfaces
ros2 topic info -v /position_controller/commands
ros2 topic echo /joint_states --once
share=$(ros2 pkg prefix --share mujoco_ros2_control_demos)
ls "$share/launch" "$share/config"
cat "$share/config/controllers.yaml"
```

Check that `position_controller` is active and claims position interfaces. Locate its joint list in the YAML file. The two values in the command array specify **absolute positions in radians**, first for `joint1`, then for `joint2`. The state broadcaster may include gripper joints. Match each measured value to its entry in `JointState.name`.

Use only the local simulation. Stop if you see a hardware driver, a competing command publisher or an unexpected subscriber. Resolve the discrepancy before sending a command.

## Run a single step

Write down the initial positions and predict the direction of each joint. Send one message.

```bash
ros2 topic pub --once /position_controller/commands \
  std_msgs/msg/Float64MultiArray "{data: [0.5, -0.5]}"
ros2 topic echo /joint_states --once
```

The first sample may arrive during motion. Repeat the measurement after a few seconds. Subtract each measured position from its target. Keep the actual observations even if the error seems unexpectedly large.

## Compare two views

```bash
ros2 topic info -v /robot_description
ros2 topic info -v /tf
ros2 topic info -v /joint_states
rviz2
```

If the description and transforms are available, add **RobotModel** and **TF** in RViz. Choose the description topic `/robot_description` and set **Fixed Frame** to the root of the TF tree. Compare the pose with MuJoCo. Keep `joint_state_publisher_gui` closed, since a second source of joint states would mix slider values with the measurements.

**Check yourself.** Point to the command order in the controller configuration and the measured order in a live message. Explain why a subscriber that always uses the first two entries could report the wrong angles.

---

[Module contents](README.md) · [Course overview](../../README.md)
