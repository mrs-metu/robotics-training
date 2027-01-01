# 04 · Robotics and simulation

**Weeks 9–12** · Use the same ROS 2 interface to study two arms, a quadruped and a two-wheel car. Run MuJoCo as a C++ device process. Change a separate controller and verify the result from measured data.

| Lesson | What you will do |
|---|---|
| [4.1 · Trace a moving joint from URDF to RViz](01-urdf-tf2-rviz.md) | Predict the tip position and verify it with tf2. |
| [4.2 · Build a robot that accepts ROS 2 commands](02-reference-simulation.md) | Test the device without a controller and examine FR3 limits. |
| [4.3 · Trace a command through the external controller](03-feedback-tracker.md) | Follow a reference from a ROS callback to the FR3 and UR5e motors. |
| [4.4 · Configure the launch and inspect Go1](04-combined-launch.md) | Follow a foot and the floating trunk, then check all four robots. |
| [4.4b · Build a two-wheel differential-drive car](04b-differential-drive.md) | Model a chassis and wheels, drive an arc and add a rangefinder. |
| [4.5 · Record and compare two FR3 responses](05-record-and-compare.md) | Compare reference and measurement with rqt, rosbag and CSV. |
| [4.6 · Test the physics of one joint](06-single-joint-physics.md) | Predict magnetic acceleration and check drag on an isolated rotor. |
| [4.7 · Replace the controller or the robot](07-adapt-to-the-lab.md) | Swap one process and plan a sensor, driver or physics extension. |
| [4.8 · Robotics references and search tasks](08-resources.md) | Verify a modeling choice or interface in the documentation. |
| [4.9 · Ten-minute terminal demonstration](09-terminal-demonstration.md) | Launch, explain, change and verify your own system. |

**Working files** · [Device interface](../../robots/README.md) · [Model descriptions](../../robots/mrs_models/README.md) · [C++ controller](../../robots/mrs_control/controller.cpp)

[Course overview](../../README.md) · [Previous module](../03-ros2/README.md)
