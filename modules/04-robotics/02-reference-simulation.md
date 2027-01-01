# 4.2 · Build a robot that accepts ROS 2 commands

Your first run will have **no external controller**. Start the simulator, observe the joint states, send one packet from a second terminal and watch what happens when it expires. Then use the same executable for the two arms and the quadruped.

## Build the five linked packages

Complete [Lesson 1.3](../01-environment/03-build-tools-and-python.md) and the [Jazzy installation](../01-environment/05-install-ros.md). In a fresh Bash shell with the virtual environment inactive, run the following.

```bash
export LAB="$HOME/git/robotics-training"
cd "$LAB"
source /opt/ros/jazzy/setup.bash
bash tools/build_robots.sh
```

Read [build_robots.sh](../../tools/build_robots.sh). It finds the C++ headers and shared library in the pinned MuJoCo wheel, checks the links and invokes `colcon build --symlink-install` from `~/ros_ws`. The ROS processes use compiled C++17. The wheel provides MuJoCo without a second installation of the engine. Rebuild after editing C++ or moving the clone or virtual environment. A clean build should finish five packages.

**Every run terminal** needs the following setup, including the terminal used for CLI commands. Run one robot at a time. Use this local ROS domain only for simulation. Keep robot drivers disconnected.

```bash
export LAB="$HOME/git/robotics-training"
source /opt/ros/jazzy/setup.bash
source ~/ros_ws/install/local_setup.bash
export ROS_DOMAIN_ID=46 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
ros2 pkg executables mrs_sim
ros2 pkg executables mrs_control
```

Expect `mrs_sim simulator` and `mrs_control controller`. If one is missing, inspect `colcon list` inside `~/ros_ws` and `ros2 pkg prefix mrs_sim` before editing any source.

## Move the car without a controller

In A run `ros2 launch mrs_sim robot.launch.py robot:=diff_drive`. No desktop is required. Append `viewer:=true` for the native MuJoCo window or `rviz:=true` for the URDF view. The car is stationary. In B, inspect the graph.

```bash
ros2 node list
ros2 node info /diff_drive/simulator
ros2 topic echo /diff_drive/joint_states --once
ros2 topic echo /diff_drive/command_fresh --once
```

Expect two stationary wheel joints and `false`. In B, send **one complete device command**, with names in reverse order, then read the base position.

```bash
ros2 topic pub --once /diff_drive/command sensor_msgs/msg/JointState \
  "{name: [right_wheel_joint, left_wheel_joint], velocity: [4.0, 4.0]}"
ros2 topic echo /diff_drive/base_pose --once
```

A 0.05 m wheel at 4 rad/s gives 0.20 m/s ideally. At 250 ms the device zeros the velocity request. Expect a short forward displacement on the order of 5 cm. Actual travel depends on acceleration, slip and coasting. Why would a position motor behave differently? Run [the port checks](../../tools/check_ports.py) with the controller still disabled.

```bash
python3 "$LAB/tools/check_ports.py"
```

Stop the launch with Ctrl+C. Never publish directly to `command` while a controller owns that topic.

## Fetch three physical models once

```bash
python3 "$LAB/robots/mrs_models/fetch_models.py"
python3 "$LAB/robots/mrs_models/fetch_models.py" --check
```

The [downloader](../../robots/mrs_models/fetch_models.py) fetches about 72 MiB of pinned XML, meshes and notices from MuJoCo Menagerie. It checks every file against a [manifest](../../robots/mrs_models/SHA256SUMS). For a smaller download append a robot ID to both commands. The default cache is `~/.cache/mrs_models`. The two-wheel car works offline straight from the repository.

## Inspect the Franka Research 3

![Franka FR3 home pose rendered from the MuJoCo scene](../../docs-assets/simulation/fr3.png)

```bash
ros2 launch mrs_sim robot.launch.py robot:=fr3 viewer:=true
```

On a headless system omit `viewer:=true`. In B compare `ros2 topic echo /fr3/joint_states --once` with [fr3.yaml](../../robots/mrs_models/fr3.yaml). Identify the joint that must stay negative and the one that must stay positive. A seven-zero reset vector violates both limits. Locate these bounds in the downloaded MJCF.

Open [the model lab](../../robots/mrs_models/README.md) to compare all three sets of home coordinates with tf2. The exact reset pose is sampled before gravity, friction and actuator response change it. Stop the controller-free launch before continuing.

---

[Module contents](README.md) · [Course overview](../../README.md)
