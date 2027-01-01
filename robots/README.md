# The robot interface

Inspect the [FR3 in RViz](../modules/04-robotics/01-urdf-tf2-rviz.md) and then [run the C++ simulator](../modules/04-robotics/02-reference-simulation.md). Use a computer disconnected from robot hardware and other students’ ROS systems. Launch one robot at a time because the frame names in TF are shared.

| Package | Responsibility | Open first |
|---|---|---|
| [mrs_models](mrs_models/README.md) | Kinematics, actuator names, limits, geometry, model provenance | [FR3](mrs_models/fr3.yaml) · [UR5e](mrs_models/ur5e.yaml) · [Go1](mrs_models/go1.yaml) · [two-wheel car](mrs_models/diff_drive.yaml) |
| [mrs_sim](mrs_sim/) | Replace a physical device with a C++ MuJoCo process | [Device driver](mrs_sim/sim.cpp) · [physics](mrs_sim/plant.hpp) · [viewer](mrs_sim/viewer.hpp) |
| [mrs_control](mrs_control/) | Run a separate ROS 2 controller on a worker thread | [ControllerFrame](mrs_control/controller.cpp) · [ControlLaw](mrs_control/policy.hpp) · [tests](mrs_control/check_policy.cpp) |

## Contract

The namespace is one of `/fr3`, `/ur5e`, `/go1` and `/diff_drive`. The [launch file](mrs_sim/robot.launch.py) selects the YAML profile, process arguments and URDF. Each topic below is relative to that namespace.

| Topic | ROS 2 type | Publisher and interpretation |
|---|---|---|
| `target` | sensor_msgs/msg/JointState | Operator to posture controller. One or more unique joint names and desired positions in radians. Other references stay unchanged. |
| `cmd_vel` | geometry_msgs/msg/Twist | Operator to car controller. Forward speed in m/s and yaw rate in rad/s. Send repeatedly. |
| `command` | sensor_msgs/msg/JointState | External controller to device. Exactly one value per named motor joint. Use only position in rad for the arms and Go1, or only velocity in rad/s for the car. Leave effort empty. |
| `joint_states` | sensor_msgs/msg/JointState | Device feedback. Named position, velocity and generalized actuator effort in rad, rad/s and N·m. Effort excludes contact and passive forces. |
| `base_pose` | geometry_msgs/msg/PoseStamped | Device root in world coordinates, in metres with a quaternion. Simulation ground truth. The fixed arm root is the origin. |
| `command_fresh` | std_msgs/msg/Bool | Device has accepted a full command within 250 ms. This does not establish that a human is still issuing targets. |
| `robot_description` | std_msgs/msg/String | The robot state publisher supplies the URDF to RViz and sends the corresponding transforms on the shared TF topics. |

Position motors retain the reset reference until the first valid command, then hold the last accepted reference on timeout. Velocity motors default to zero. The device rejects an invalid packet as a unit. The external controller stops publishing when feedback is over 100 ms old. A car controller with live feedback zeros both speeds after 300 ms without a Twist. Timeouts use local monotonic receipt times. Delayed or replayed packets may look fresh.

The simulator steps at the MJCF time step (2 ms here). The target state publication interval is 10 ms. The control worker uses a 5 ms schedule and a bounded measured interval. ROS messages use the node clock. These are best-effort desktop processes, without deterministic scheduling or a published simulation clock.

## Replace a process

Use `controller:=false` and keep the simulator running. Feed the same joint state stream to your own controller and publish complete commands to the same device port. Only one process should own that port. For a new device, reproduce the interface in a separate driver and review units, latency, command semantics and the hardware safety design on their own merits. The teaching controller assumes a reset pose on startup. It is unsuitable for a running physical robot.
