# 4.8 · Robotics references and search tasks

Use the following searches to practise finding an answer directly in the documentation. Save the relevant section and one observation from your own setup.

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
