# 3.4 · Build the nodes and diagnose a silent subscriber

## Build once

In the build terminal from lesson 3.1, load only the base ROS installation. Run colcon from the workspace root.

```bash
cd "$HOME/ros_ws"
colcon build --symlink-install --packages-select mrs_source mrs_reader
```

Look for two successfully built packages. The selection leaves the simulation packages for Module 4. If the build fails, start with the first error in the failing package.

The `ln -sr` links in `src/` tell colcon where the sources live. The `--symlink-install` option lets colcon link suitable files into the install tree. C++ changes still require compilation. Rebuild after adding a new resource or changing the package metadata.

## Run in three terminals

Prepare terminals A, B and C as in lesson 3.1. In each, run this additional command to make the packages in your workspace visible on top of the base ROS installation.

```bash
source "$HOME/ros_ws/install/local_setup.bash"
ros2 pkg prefix mrs_reader
```

Check that the prefix is inside `~/ros_ws/install`. A different prefix means this shell could be running another copy.

| Terminal | Command | Expected observation |
|---|---|---|
| A | `ros2 run mrs_source angle_source` | The process stays alive. It may print nothing. |
| B | `ros2 run mrs_reader reader` | Values cycle through 0, π/2, π and 3π/2 rad. You may join at any point in the cycle. |
| C | `ros2 node info /angle_reader` | Find the subscription name and type. |
| C | `ros2 topic hz /angle_rad` | Expect about 10 Hz. Stop measuring with Ctrl+C. |
| C | `ros2 param set /angle_reader offset_rad 0.1` | Readings in B increase by 0.1 rad. |
| C | `ros2 topic echo /angle_rad --once` | The raw sample still belongs to the original sequence. |

![A live ROS 2 terminal with one publisher and one subscriber on /angle_rad, followed by a raw reading.](../../docs-assets/ros2/connected-reader.png)

*Terminal capture with the source and reader connected. Your first sample can differ. The capture uses direct discovery (`--no-daemon`), allows two seconds for discovery (`--spin-time 2`) and sends diagnostics to a file (`2>>dds.log`). You can use the simpler commands above.*

## Fault 1 · A name mismatch

Stop B with Ctrl+C and restart the reader in B with a remapping rule.

```bash
ros2 run mrs_reader reader --ros-args -r angle_rad:=missing
```

In C, inspect both topics. Check the publisher and subscription counts before opening the graph.

```bash
ros2 topic info -v /angle_rad
ros2 topic info -v /missing
ros2 run rqt_graph rqt_graph
```

The source and reader are both running. Which topic has the publisher, and which has the reader? Reconnect the two without editing either program. Confirm that messages arrive again.

![The publisher is on /angle_rad and the subscriber is on /missing. Both topics have type std_msgs/msg/Float64.](../../docs-assets/ros2/remapped-reader.png)

*Terminal capture after remapping the reader. Compare the two endpoint counts with the connected run. Both topics still have the same message type.*

## Fault 2 · Incompatible delivery settings

Inspect `ros2 topic info -v /angle_rad` with both nodes running. Compare the reliability offered by the publisher with the reliability requested by the subscriber. If the middleware reports an unknown queue depth, check the constructor arguments in the source files.

1. Stop A. In [angle_source.cpp](../../examples/ros2_ws/src/mrs_source/src/angle_source.cpp), change only the publisher’s quality of service (QoS) from `rclcpp::QoS(10)` to `rclcpp::QoS(10).best_effort()`.
2. In the build terminal, run the following commands.

```bash
cd "$HOME/ros_ws"
colcon build --symlink-install --packages-select mrs_source
```

3. Restart A. Inspect both endpoints again. The reader asks for reliable delivery. Can a best-effort publisher meet that request?
4. Stop A, restore the original QoS, rebuild the same package and restart A. Confirm that B receives measurements again. Stop both nodes before lesson 3.5.

**Self-check.** Describe one observation that distinguishes these faults even when both leave the reader silent.

---

[Module contents](README.md) · [Course overview](../../README.md)
