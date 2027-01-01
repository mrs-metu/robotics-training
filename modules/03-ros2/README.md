# 03 · ROS 2 fundamentals

**Weeks 6–8** · Follow an angle from a C++ timer to a Python callback. Run the programs separately, start both with a launch file and recover from two deliberately broken connections. Build an rqt panel and use it to inspect live data. Then track a marker in generated frames or on your own webcam.

| Lesson | What you will do |
|---|---|
| [3.1 · Set up a ROS 2 workspace](01-workspace.md) | Compare a ROS package with a C++ library and a Python distribution. Create an empty workspace. |
| [3.1.1 · Link your Git projects to a ROS workspace](01a-workspace-links.md) | Make a link by hand, inspect the five packages and check their dependencies. |
| [3.1.2 · Create your own ROS 2 packages](01b-create-packages.md) | Generate C++ and Python starter packages in a separate practice folder. |
| [3.2 · Read the C++ publisher](02-cpp-publisher.md) | Trace ticks through a timer to an angle message. |
| [3.3 · Trace the Python subscriber](03-python-subscriber.md) | Identify the callback and the active offset. |
| [3.4 · Build the nodes and diagnose a silent subscriber](04-build-and-debug.md) | Distinguish a topic mismatch from incompatible QoS. |
| [3.5 · Start both nodes with a parameter file](05-parameters-and-launch.md) | Find the installed YAML file and verify its value at runtime. |
| [3.6 · Choose an interface for each task](06-interfaces.md) | Use topics, services, actions and parameters for different tasks. |
| [3.7 · Record, replay and measure](07-record-and-replay.md) | Recover measurements after the original publisher stops. |
| [3.7.1 · Build an operator panel in rqt](07a-rqt-panel.md) | Send commands, inspect a live heading and save the layout. |
| [3.7.2 · Connect a webcam and track a red marker](07b-camera.md) | Test image conversion and tracking with simulated or live video. |
| [3.8 · ROS 2 Jazzy reading guide](08-resources.md) | Find a Jazzy-specific answer in the ROS 2 documentation. |

**Ready to move on?** From a clean terminal, find the package, launch it, change a parameter and inspect the resulting message stream.

[Course overview](../../README.md) · [Previous module](../02-programming/README.md) · [Next module](../04-robotics/README.md)
