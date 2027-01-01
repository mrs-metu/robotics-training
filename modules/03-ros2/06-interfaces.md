# 3.6 · Choose an interface for each task

Consider how long each operation takes, who starts it and whether the caller needs progress updates.

| Task | Interface | Question |
|---|---|---|
| Continuous measurement | Topic and message | Does the reader need every sample or only the most recent one? |
| Quick request and response | Service | How will the caller know whether the reset succeeded? |
| Motion with progress and cancellation | Action | Which values define the goal, feedback and final result? |
| Adjustable node setting | Parameter | Which value should the node load on its next start? |

## Inspect a measurement

```bash
ros2 interface show std_msgs/msg/Float64
```

Which fields would tell you the acquisition time, joint name and angle unit? Sketch a custom message that carries a timestamp and explicitly identifies the angle in radians. Explain why receiving a message at a particular time does not tell you exactly when the sensor sampled it.

## Reset and rotate a simulated robot

In a graphical ROS terminal, start turtlesim.

```bash
ros2 run turtlesim turtlesim_node
```

In another terminal, inspect the reset service and call it. You can also call it from **Plugins → Services → Service Caller** in `rqt`.

```bash
ros2 service type /reset
ros2 interface show std_srvs/srv/Empty
ros2 service call /reset std_srvs/srv/Empty "{}"
```

Inspect the available actions, then ask the turtle to turn to an absolute heading of 1.57 rad. Watch feedback arrive before the result.

```bash
ros2 action list -t
ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute \
  "{theta: 1.57}" --feedback
```

Stop turtlesim after the experiment. Compare the lifetime of a velocity command, a reader offset and an active motion goal. Which of them could you cancel?

## Independent extension

Add a sample counter to the Python reader and reset it through a `std_srvs/srv/Trigger` service. Declare `std_srvs` in the reader manifest. Rebuild the two packages and source the overlay as in [Lesson 3.4](04-build-and-debug.md). Show the count before and after the reset, and confirm that the angle stream continues.

Then reverse the language roles. Write a Python source and a C++ reader that can each work with the corresponding original node. Test one publisher at a time. Use `git -C "$LAB" diff` to locate the exact files changed through the workspace links and commit the working extension on your exercise branch.

---

[Module contents](README.md) · [Course overview](../../README.md)
