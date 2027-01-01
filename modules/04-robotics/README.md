# 04 · Robotics and simulation

**Weeks 9–12** · Use the same ROS 2 interface to study two arms, a quadruped and a two-wheel car. Run MuJoCo as a C++ device process. Change a separate controller and verify the result from measured data.

| **Franka FR3** | **Universal Robots UR5e** |
|---|---|
| ![Franka FR3 at home](../../docs-assets/simulation/fr3.png) | ![UR5e at home](../../docs-assets/simulation/ur5e.png) |
| **Unitree Go1** | **Differential-drive car** |
| ![Unitree Go1 quadruped](../../docs-assets/simulation/go1.png) | ![The two-wheel car students will build](../../docs-assets/simulation/diff_drive.png) |

Begin with the FR3 viewer in 4.1. It runs from the clone with ROS 2 Jazzy. In 4.2 you will build the simulator, run the car offline and fetch the detailed arm and legged robot models. All motion exercises use simulated devices with hardware drivers disconnected.

| Lesson | What you will do |
|---|---|
| [4.1 · Turn the FR3 base and measure the tool position in RViz](01-urdf-tf2-rviz.md) | Use the seven sliders, check the wrist coordinates and add a 50 mm probe. |
| [4.2 · Send a wheel command and watch the car stop](02-reference-simulation.md) | Measure a 5 cm move and compare the FR3 pose with the slider model. |
| [4.3 · Trace a command through the external controller](03-feedback-tracker.md) | Follow a reference from a ROS callback to the FR3 and UR5e motors. |
| [4.4 · Configure the launch and inspect Go1](04-combined-launch.md) | Follow a foot and the floating trunk, then check all four robots. |
| [4.4.1 · Build a two-wheel differential-drive car](04b-differential-drive.md) | Model a chassis and wheels, drive an arc and add a rangefinder. |
| [4.5 · Record and compare two FR3 responses](05-record-and-compare.md) | Compare reference and measurement with rqt, rosbag and CSV. |
| [4.6 · Measure the torque holding up an FR3 arm](06-single-joint-physics.md) | Check the shoulder servo torque. Then isolate magnetic torque and drag on a rotor. |
| [4.7 · Stop the FR3 controller and keep the simulator running](07-adapt-to-the-lab.md) | Run the controller separately and verify that the device still reports after it exits. |
| [4.8 · Robotics references and search tasks](08-resources.md) | Use documentation to explain an 8 mm difference in the UR5e tool height. |
| [4.9 · Ten-minute terminal demonstration](09-terminal-demonstration.md) | Launch, explain, change and verify your own system. |

**Working files** · [Device interface](../../robots/README.md) · [Model descriptions](../../robots/mrs_models/README.md) · [C++ controller](../../robots/mrs_control/controller.cpp)

[Course overview](../../README.md) · [Previous module](../03-ros2/README.md)
