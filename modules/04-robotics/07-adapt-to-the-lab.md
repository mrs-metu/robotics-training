# 4.7 · Replace the controller or the robot

Keep the [topic contract](../../robots/README.md) fixed and change one process. A simulator stands in for a device. A controller receives state and sends commands. Either can be replaced independently.

## Find the boundaries in the source

The lab's earlier [ros_custom_controller](https://github.com/MEfeTiryaki/ros_custom_controller) and [ros_node_utils](https://github.com/MEfeTiryaki/ros_node_utils) provide historical design context. Look for the division of responsibilities between `RobotContainerBase` and `ControllerFrameBase`. Those are older ROS sources. The exercises use only the ROS 2 packages in this clone.

| Responsibility | Teaching implementation | Replacement exercise |
|---|---|---|
| Device state, input validation and actuator limits | [Simulator](../../robots/mrs_sim/sim.cpp) and [Plant](../../robots/mrs_sim/plant.hpp) | Keep receipt times and name validation when changing the model. |
| Incoming ROS messages and consistent data snapshots | [ControllerFrame](../../robots/mrs_control/controller.cpp) | Locate both critical sections and explain why numerical work runs outside the lock. |
| Periodic task computation | [ControlLaw::advance](../../robots/mrs_control/policy.hpp) | Implement a new policy or replace this process with a lab controller. |
| Startup and configuration | [Launch file](../../robots/mrs_sim/robot.launch.py) and [models](../../robots/mrs_models/README.md) | Keep the same ROS namespace, units and command mode. |

## Replace just the controller

1. Run `ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=false` from a [prepared terminal](02-reference-simulation.md). Verify that `ros2 topic info /fr3/command` reports zero publishers.
2. In a separate process subscribe to `/fr3/joint_states`. Discard incomplete or stale measurements. Index positions by name. Initialise a reference from a validated pose before commanding any motion.
3. Provide a complete `sensor_msgs/msg/JointState` on `/fr3/command`. Use `name` and `position` only. Begin with the nominal home references from [the YAML](../../robots/mrs_models/fr3.yaml), then slew joint 1 by 0.05 rad. Verify that exactly one node publishes the commands.
4. End the new process. The simulator should remain alive. Observe `command_fresh` go false. Explain why holding a reference is different from holding a measured position.

For a first implementation, change `Posture` in the existing controller. Build only `mrs_control` in a fresh Jazzy shell inside `~/ros_ws` with `colcon build --symlink-install --packages-select mrs_control`. Launch the updated system with `controller:=true` after stopping the old simulation. What test proves the simulator code stayed unchanged?

## Extend the lab framework

Keep trajectory generation, inverse kinematics, inverse dynamics and impedance control in external controller code. For a Cartesian position experiment, use your own kinematic model in that process. Compute a joint reference, validate it, then send it over the existing port. The controller package must compile without linking MuJoCo.

The three Menagerie profiles expose position servos. The car exposes wheel velocity servos. **Torque control requires an explicit new interface.** An effort-mode experiment would need a matching motor model, an effort command field, consistent limits and a suitable failure response. Writing torque values into a position field changes their physical meaning.

Choose an extension and show one quantitative check.

- **Sensor.** Add the rangefinder from [the car lesson](04b-differential-drive.md). Publish the reading with a frame and timestamp. Read it from a separate node. Check its value at reset.
- **Camera.** Add a fixed camera frame to the URDF and a corresponding MJCF camera. A frame provides geometry. To produce images, implement a rendering and image publishing path, then reuse the subscriber from [Lesson 3.7b](../03-ros2/07b-camera.md). Compare its frame ID and pixel encoding with the original camera source.
- **Physics.** Apply the drag law from [the rotor exercise](06-single-joint-physics.md) to a named simulated degree of freedom. Write the external force each step before integration. Check that its mechanical power is never positive.
- **Hardware preparation.** Write down the units, sign, calibration, limits, update rate and loss-of-communication behavior of a proposed encoder or motor driver. Use recorded or synthetic data to test a simulated sign error and missing samples. Keep this exercise offline.

**Demonstrate the change.** Trace one measurement, point to the operation that changes the command and explain what would need a separate review before using physical hardware.

---

[Module contents](README.md) · [Course overview](../../README.md)
