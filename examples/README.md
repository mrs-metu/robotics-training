# Source examples

Choose a starting point below. Open the linked lesson first for the environment, commands and expected results. Keep generated recordings and plots in the `runs/` folder used in each lesson.

| Example | Source | Lesson |
|---|---|---|
| Object-oriented programming | [Paired Python and C++ programs](programming/oop/) | [2.1.2 · Create two encoder objects](../modules/02-programming/01b-objects.md) · [2.4.1 · Override a sensor method](../modules/02-programming/04a-sensors.md) |
| C++ encoder and tests | [CMake targets](programming/cpp/CMakeLists.txt) · [encoder](programming/cpp/encoder.cpp) | [2.2 · Compile and link](../modules/02-programming/02-cpp-build.md) |
| Python encoder and tests | [Package](programming/py/src/lab_encoder/__init__.py) · [tests](programming/check_encoder.py) | [2.3 · Package and import](../modules/02-programming/03-python-package.md) |
| Concurrent measurements | [C++](programming/cpp/log_angles.cpp) · [Python](programming/log_angles.py) · [verifier](programming/check_logs.py) | [2.4.2 · Threads](../modules/02-programming/04b-threads.md) |
| First-order response | [Numerical and analytical models](programming/response.py) | [2.5 · Plot a response](../modules/02-programming/05-step-response.md) |
| ROS 2 workspace | [C++ source](ros2_ws/src/mrs_source/src/angle_source.cpp) · [Python reader](ros2_ws/src/mrs_reader/mrs_reader/reader.py) | [3.1 · Prepare the workspace](../modules/03-ros2/01-workspace.md) |
| ROS configuration | [Launch](ros2_ws/src/mrs_reader/launch/angles.launch.py) · [YAML](ros2_ws/src/mrs_reader/config/reader.yaml) | [3.5 · Apply an offset](../modules/03-ros2/05-parameters-and-launch.md) |
| Operator panel | Turtlesim, rqt Service Caller and Plot | [3.7.1 · Save a working panel](../modules/03-ros2/07a-rqt-panel.md) |
| Camera and marker measurement | [Source](vision/camera.py) · [Tracker](vision/tracker.py) · [Measurement](vision/marker.py) | [3.7.2 · Track a marker](../modules/03-ros2/07b-camera.md) |
| Franka FR3 in RViz | [Launch the joint sliders](robotics/fr3_view.launch.py) · [Robot description](../robots/mrs_models/fr3.urdf) | [4.1 · Move the FR3 and measure the tool position](../modules/04-robotics/01-urdf-tf2-rviz.md) |
| C++ MuJoCo simulator | [Device contract](../robots/README.md) · [models](../robots/mrs_models/README.md) · [launch](../robots/mrs_sim/robot.launch.py) | [4.2 · Build and run](../modules/04-robotics/02-reference-simulation.md) |
| External C++ controller | [Worker](../robots/mrs_control/controller.cpp) · [policies](../robots/mrs_control/policy.hpp) · [test](../tools/check_robot.py) | [4.3 · Follow a target](../modules/04-robotics/03-feedback-tracker.md) |
| Two-wheel car | [MJCF](../robots/mrs_models/diff_drive.xml) · [URDF](../robots/mrs_models/diff_drive.urdf) · [YAML](../robots/mrs_models/diff_drive.yaml) | [4.4.1 · Build a car](../modules/04-robotics/04b-differential-drive.md) |
| Tracking experiment | [FR3 launch](robotics/bench.launch.py) · [CSV observer](robotics/track.py) | [4.5 · Compare runs](../modules/04-robotics/05-record-and-compare.md) |
| Joint physics | [Simulation](robotics/magnet.py) | [4.6 · Check the physics](../modules/04-robotics/06-single-joint-physics.md) |
| Local Git tools | [Status and updates](../tools/git/git_directory_tools.bash) · [workspace links](../tools/git/link_workspace.sh) · [offline tests](../tools/git/test_tools.py) | [1.2.2 · Use Bash shortcuts](../modules/01-environment/02b-github-and-copilot.md) · [3.1.1 · Link packages](../modules/03-ros2/01a-workspace-links.md) |

[Course overview](../README.md)
