# 4.7 · Stop the FR3 controller and keep the simulator running

Keep the [topic contract](../../robots/README.md) fixed and change one process. A simulator stands in for a device. A controller receives state and sends commands. Either can be replaced independently.

![The FR3 arm in RViz. The robot state publisher continues drawing the arm while the controller is offline.](../../docs-assets/simulation/rviz-fr3.png)

*Your test is to stop the controller, keep seeing the arm and prove from the terminal that new joint measurements are still arriving.*

## Run the controller in its own terminal

Use the [run-terminal setup](02-reference-simulation.md#prepare-every-run-terminal) in A, B and C. Keep hardware drivers disconnected. First capture the configuration that the normal launch gives the controller.

**A** · Start the usual system.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=true
…
[INFO] [controller-2]: process started …
…
```

**B** · Create a place for the settings. Use a fresh filename below if an earlier experiment needs to be preserved.

```console
$ mkdir -p runs
(no output)
```

Save the controller’s active parameters. The `>` redirects the YAML output into the file.

```console
$ ros2 param dump /fr3/controller > runs/fr3-controller.yaml
(no output)
```

Open `runs/fr3-controller.yaml`. Find the node name, `ros__parameters`, `joints`, `home` and `speed`. Compare the structure with [fr3.yaml](../../robots/mrs_models/fr3.yaml). The launch file selects and reformats values from the robot configuration before starting the controller.

**A** · Stop the launch with **Ctrl+C**. Wait for the prompt, then launch the simulator and RViz without the controller. Omit `rviz:=true` when working headless.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=false rviz:=true
…
[INFO] [simulator-1]: process started …
[INFO] [robot_state_publisher-2]: process started …
…
```

**C** · Check the command topic. Wait for ROS discovery after each restart. The simulator should be the only subscriber and there should be no publisher. Resolve unexpected connections before you continue.

```console
$ ros2 topic info /fr3/command
Type: sensor_msgs/msg/JointState
Publisher count: 0
Subscription count: 1
```

**B** · Start just the controller. The namespace `/fr3` matches the parameter file and connects its relative topic names to this simulated robot.

```console
$ ros2 run mrs_control controller --ros-args -r __ns:=/fr3 --params-file runs/fr3-controller.yaml
(running silently)
```

**C** · Repeat the topic check. You should see one publisher. Verify that the simulator has received a recent packet.

```console
$ ros2 topic echo /fr3/command_fresh std_msgs/msg/Bool --once
data: true
---
```

Make the arm move and check that the original reference is restored. The observed displacement varies with sampling time.

```console
$ python3 tools/check_robot.py fr3
/fr3 moved 0.0413 rad at fr3_joint1
PASS · original reference restored
```

**B** · Stop only the controller with **Ctrl+C**. Wait at least 250 ms. **C** · Check for a recent packet again.

```console
$ ros2 topic echo /fr3/command_fresh std_msgs/msg/Bool --once
data: false
---
```

The arm remains visible. A frozen picture alone could be misleading. Read a state twice and compare `header.stamp`. A new timestamp shows that the simulator is still reporting.

```console
$ ros2 topic echo /fr3/joint_states --once --field header.stamp
sec: 1798811512
nanosec: 638909102
---
```

The FR3 servos retain their last references. The two-wheel car instead sets its velocity targets to zero on timeout. Explain why a held reference can still allow a small position change. Stop A before starting another simulation.

## Find the boundaries in the source

The lab's earlier [ros_custom_controller](https://github.com/MEfeTiryaki/ros_custom_controller) and [ros_node_utils](https://github.com/MEfeTiryaki/ros_node_utils) provide historical design context. Look for the division of responsibilities between `RobotContainerBase` and `ControllerFrameBase`. Those are older ROS sources. The exercises use only the ROS 2 packages in this clone.

| Responsibility | Teaching implementation | Replacement exercise |
|---|---|---|
| Device state, input validation and actuator limits | [Simulator](../../robots/mrs_sim/sim.cpp) and [Plant](../../robots/mrs_sim/plant.hpp) | Keep receipt times and name validation when changing the model. |
| Incoming ROS messages and consistent data snapshots | [ControllerFrame](../../robots/mrs_control/controller.cpp) | Locate both critical sections and explain why numerical work runs outside the lock. |
| Periodic task computation | [ControlLaw::advance](../../robots/mrs_control/policy.hpp) | Implement a new policy or replace this process with a lab controller. |
| Startup and configuration | [Launch file](../../robots/mrs_sim/robot.launch.py) and [models](../../robots/mrs_models/README.md) | Keep the same ROS namespace, units and command mode. |

## Replace just the controller

1. Repeat the controller-free launch above. Confirm that the command topic has zero publishers. Keep the supplied controller stopped.
2. In a separate process subscribe to `/fr3/joint_states`. Discard incomplete or stale measurements. Index positions by name. Initialise a reference from a validated pose before commanding any motion.
3. Provide a complete `sensor_msgs/msg/JointState` on `/fr3/command`. Use `name` and `position` only. Begin with the nominal home references from [the YAML](../../robots/mrs_models/fr3.yaml), then slew joint 1 by 0.05 rad. Verify that exactly one node publishes the commands.
4. End the new process. The simulator should remain alive. Observe `command_fresh` go false. Explain why holding a reference is different from holding a measured position.

For a first implementation, change `Posture` in the existing controller. In a fresh terminal in `~/ros_ws`, rebuild only the control package.

```console
$ colcon build --symlink-install --packages-select mrs_control
…
Summary: 1 package finished …
```

 Launch the updated system with `controller:=true` after stopping the old simulation. What test proves the simulator code stayed unchanged?

## Extend the lab framework

Keep trajectory generation, inverse kinematics, inverse dynamics and impedance control in external controller code. For a Cartesian position experiment, use your own kinematic model in that process. Compute a joint reference, validate it, then send it over the existing port. The controller package must compile without linking MuJoCo.

The three Menagerie profiles expose position servos. The car exposes wheel velocity servos. **Torque control requires an explicit new interface.** An effort-mode experiment would need a matching motor model, an effort command field, consistent limits and a suitable failure response. Writing torque values into a position field changes their physical meaning.

Choose an extension and show one quantitative check.

- **Sensor.** Add the rangefinder from [the car lesson](04b-differential-drive.md). Publish the reading with a frame and timestamp. Read it from a separate node. Check its value at reset.
- **Camera.** Add a fixed camera frame to the URDF and a corresponding MJCF camera. A frame provides geometry. To produce images, implement a rendering and image publishing path, then reuse the subscriber from [Lesson 3.7.2](../03-ros2/07b-camera.md). Compare its frame ID and pixel encoding with the original camera source.
- **Physics.** Apply the drag law from [the rotor exercise](06-single-joint-physics.md) to a named simulated degree of freedom. Write the external force each step before integration. Check that its mechanical power is never positive.
- **Hardware preparation.** Write down the units, sign, calibration, limits, update rate and loss-of-communication behavior of a proposed encoder or motor driver. Use recorded or synthetic data to test a simulated sign error and missing samples. Keep this exercise offline.

**Demonstrate the change.** Trace one measurement, point to the operation that changes the command and explain what would need a separate review before using physical hardware.

---

[Module contents](README.md) · [Course overview](../../README.md)
