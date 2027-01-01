# 3.4 · Build the nodes and diagnose a silent subscriber

## Build once

Use the **build terminal** from [Lesson 3.1](01-workspace.md), with only the base ROS installation loaded. Move to the main workspace, where the five links live. Leave your separate practice files in their own folder.

```console
$ cd ~/ros_ws
(no output)
```

Choose just the encoder packages with `--packages-select`. This leaves the simulation packages for Module 4. The first build may take a few minutes. Wait for the summary. Your times will differ.

```console
$ colcon build --symlink-install --packages-select mrs_source mrs_reader
Starting >>> mrs_source
Finished <<< mrs_source [9.21s]
Starting >>> mrs_reader
Finished <<< mrs_reader [1.32s]

Summary: 2 packages finished [10.8s]
```

If the build fails, start with the first error in the failing package. Check the names against the list in Lesson 3.1.

The `ln -sr` links in `src/` tell colcon where the sources live. The `--symlink-install` option lets colcon link suitable files into the install tree. C++ changes still require compilation. Rebuild after adding a new resource or changing the package metadata.

## Run in three terminals

Keep the build terminal separate. Prepare **A**, **B** and **C** using [section 1 of Lesson 1.6](../01-environment/06-check-the-environment.md). These will be your **runtime terminals**. Each needs the following two steps.

First load the workspace on top of the base ROS installation. This extra layer of packages is called an **overlay**. Sourcing the file changes the current shell only.

```console
$ source ~/ros_ws/install/local_setup.bash
(no output)
```

Check the reader's installation path in each terminal. Compare this with `Package not found` in Lesson 3.1. A path outside `~/ros_ws/install` could mean this shell is running another copy.

```console
$ ros2 pkg prefix mrs_reader
/home/ada/ros_ws/install/mrs_reader
```

**A** — Start the simulated encoder. Its timer sends one message every 100 milliseconds. The program prints no readings. Leave it running.

```console
$ ros2 run mrs_source angle_source
(running silently)
```

**B** — Start the reader. Each line shows a timestamp, the node name and the angle in radians. You can join at any point in the cycle. Leave B running.

```console
$ ros2 run mrs_reader reader
[INFO] […] [angle_reader]: 0.0000 rad
[INFO] […] [angle_reader]: 1.5708 rad
[INFO] […] [angle_reader]: 3.1416 rad
[INFO] […] [angle_reader]: 4.7124 rad
…
```

**C** — Inspect the running node. Look for the topic and message type under `Subscribers`. If the node is missing, allow a few seconds for discovery and check that all three domain IDs match.

```console
$ ros2 node info /angle_reader
/angle_reader
  Subscribers:
    /angle_rad: std_msgs/msg/Float64
  Publishers:
    /parameter_events: rcl_interfaces/msg/ParameterEvent
    /rosout: rcl_interfaces/msg/Log
…
```

**C** — Estimate the rate of incoming messages. How many 100 millisecond intervals fit in a second?

```console
$ ros2 topic hz /angle_rad
average rate: 10.029
    min: 0.085s max: 0.115s std dev: 0.00775s window: 11
…
```

Wait for a few estimates near 10 Hz. Press **Ctrl+C in C only** to stop measuring. A and B should continue.

**C** — Change a parameter on the reader. Predict how B's next zero-angle reading will look.

```console
$ ros2 param set /angle_reader offset_rad 0.1
Set parameter successful
```

Watch for `0.1000 rad` in B. Now read **one raw sample** in C. The `--once` option returns the prompt after one message. Other positions in the cycle are equally valid.

```console
$ ros2 topic echo /angle_rad --once
data: 4.71238898038469
---
```

The raw sequence still contains zero, π/2, π and 3π/2. Which program applies the change?

![A live ROS 2 terminal with one publisher and one subscriber on /angle_rad, followed by a raw reading.](../../docs-assets/ros2/connected-reader.png)

*Terminal capture with the source and reader connected. Your first sample can differ. The capture uses direct discovery (`--no-daemon`), allows two seconds for discovery (`--spin-time 2`) and sends diagnostics to a file (`2>>dds.log`). You can use the simpler commands above.*

## Fault 1 · A name mismatch

Stop **B** with **Ctrl+C**. In B restart the reader with a remapping rule. The `-r` flag replaces the topic name `angle_rad` with `missing` for this run only. Leave A alone.

```console
$ ros2 run mrs_reader reader --ros-args -r angle_rad:=missing
(running silently)
```

**C** — Ask for a verbose report with `-v`. Look for the number of senders and receivers. These excerpts omit several lines of details.

```console
$ ros2 topic info -v /angle_rad
Type: std_msgs/msg/Float64
Publisher count: 1
…
Node name: angle_source
…
Subscription count: 0
```

Predict the counts on the new topic before you inspect it.

```console
$ ros2 topic info -v /missing
Type: std_msgs/msg/Float64
Publisher count: 0
Subscription count: 1
…
Node name: angle_reader
…
```

**C** — Open the graph. Refresh, then choose a view showing all topics if the unconnected topics are hidden. In Docker use the forwarded desktop on port 6080.

```console
$ ros2 run rqt_graph rqt_graph
(running silently)
```

The source and reader are both running. Which topic has the publisher, and which has the reader? Close the graph window to get C's prompt back. Stop the remapped reader in B with **Ctrl+C**. Reconnect the two without editing either program. Use the original B command above and confirm that messages arrive again.

![The publisher is on /angle_rad and the subscriber is on /missing. Both topics have type std_msgs/msg/Float64.](../../docs-assets/ros2/remapped-reader.png)

*Terminal capture after remapping the reader. Compare the two endpoint counts with the connected run. Both topics still have the same message type.*

## Fault 2 · Incompatible delivery settings

A publisher **offers** delivery settings and a subscriber **requests** them. These settings are called **quality of service (QoS)**. A reliable subscriber expects the sender to retry lost messages. A best-effort publisher gives no such guarantee.

**C** — With the original A and B running, compare both reliability lines. If the middleware reports an unknown queue depth, check the constructor arguments in the source files.

```console
$ ros2 topic info -v /angle_rad
…
Publisher count: 1
…
  Reliability: RELIABLE
…
Subscription count: 1
…
  Reliability: RELIABLE
…
```

**A** — Press **Ctrl+C**. In the supplied [angle_source.cpp](../../examples/ros2_ws/src/mrs_source/src/angle_source.cpp), change only the publisher's `rclcpp::QoS(10)` to `rclcpp::QoS(10).best_effort()`. Save the file. Make sure you edited the linked course package.

**Build terminal** — Confirm that you are in the main workspace.

```console
$ pwd
/home/ada/ros_ws
```

If you are elsewhere, return to the workspace using the first step on this page. Rebuild only the edited package.

```console
$ colcon build --symlink-install --packages-select mrs_source
Starting >>> mrs_source
Finished <<< mrs_source [8.45s]

Summary: 1 package finished [8.66s]
```

**A** — Restart the source with the original command. A or B may print a warning about incompatible QoS. Leave them running.

**C** — Look for the two reliability settings again.

```console
$ ros2 topic info -v /angle_rad
…
Publisher count: 1
…
  Reliability: BEST_EFFORT
…
Subscription count: 1
…
  Reliability: RELIABLE
…
```

Both endpoints use the same topic. Can the publisher meet the reader's request?

**Restore the example.** Stop A, remove just `.best_effort()` from your edit, save, rebuild in the build terminal and restart A. Confirm that B receives measurements again. Stop A and B with **Ctrl+C** before [Lesson 3.5](05-parameters-and-launch.md).

**Self-check.** Describe one observation that distinguishes these faults even when both leave the reader silent.

---

[Module contents](README.md) · [Course overview](../../README.md)
