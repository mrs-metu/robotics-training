# 3.8 · ROS 2 Jazzy reading guide

Use the question that matches your current task. Check that the documentation URL contains `/en/jazzy/`. If a page is unavailable, search the [Jazzy branch of the ROS 2 documentation](https://github.com/ros2/ros2_documentation/tree/jazzy) for the same tutorial. In a [prepared ROS terminal](../01-environment/06-check-the-environment.md), add `--help` to a command to check which options your installation supports. This example shows how to publish a single message. Reading the help screen sends nothing.

```console
$ ros2 topic pub --help
usage: ros2 topic pub [-h] [--stdin] [-r N] [-p N] [-1 | -t TIMES]
…
  -1, --once            Publish one message and exit
…
```

| Official ROS 2 Jazzy resource | What to look for |
|---|---|
| [01 · Workspaces and packages](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-Your-First-ROS2-Package.html) | Find where to create a package, where to build it and how to make it visible in a new shell. |
| [02 · Running nodes and using rqt](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html) | Distinguish the package from the executable in `ros2 run`. Locate the Service Caller plugin. |
| [03 · Topics and rqt_graph](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html) | Trace a command from publisher to subscriber and verify the endpoints with `ros2 topic info --verbose`. |
| [04 · C++ publishers and subscribers](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Cpp-Publisher-And-Subscriber.html) | Find the timer that controls publication and the callback that handles incoming messages in the `rclcpp` example. |
| [05 · Python publishers and subscribers](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Py-Publisher-And-Subscriber.html) | Trace the executable in `setup.py` to the Python function that starts the `rclpy` node. |
| [06 · Custom messages, services and actions](https://docs.ros.org/en/jazzy/Concepts/Basic/About-Interfaces.html) | Choose the fields for a joint measurement, a reset request and a motion goal in `.msg`, `.srv` and `.action` files. |
| [07 · Calling services](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Services/Understanding-ROS2-Services.html) | Given only a service name, discover its type and inspect its request fields from the terminal. |
| [08 · Actions and feedback](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Actions/Understanding-ROS2-Actions.html) | Distinguish the goal sent by `ros2 action send_goal` from feedback during motion and the final result. |
| [09 · Parameters and YAML](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Parameters/Understanding-ROS2-Parameters.html) | Save current values to a YAML file, load them back and query the active setting. |
| [10 · Launch files and package installation](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Using-ROS2-Launch-For-Large-Projects.html) | Find how `setup.py` installs the contents of the Python package's `launch/` and `config/` directories. |
| [11 · Recording and replaying with rosbag2](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html) | Learn how to record commands and measurements together and check the message count for each topic. |
| [12 · Movable joints in URDF](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/Building-a-Movable-Robot-Model-with-URDF.html) | Compare the axes, limits and units of revolute and prismatic joints. |
| [13 · Coordinate transforms with tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Introduction-To-Tf2.html) | Find frame relationships with `view_frames` and read one transform with `tf2_echo`. |
| [14 · Visualization in RViz](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/RViz/RViz-User-Guide/RViz-User-Guide.html) | Explain how choosing the robot base or the world as the fixed frame changes the view. |
| [15 · QoS compatibility](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Quality-of-Service-Settings.html) | Identify which combinations of offered and requested reliability are compatible. |

---

[Module contents](README.md) · [Course overview](../../README.md)
