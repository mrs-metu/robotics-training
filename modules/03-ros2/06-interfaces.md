# 3.6 · Choose an interface for each task

Consider how long each operation takes, who starts it and whether the caller needs progress updates.

| Task | Interface | Question |
|---|---|---|
| Continuous measurement | Topic and message | Does the reader need every sample or only the most recent one? |
| Quick request and response | Service | How will the caller know whether the reset succeeded? |
| Motion with progress and cancellation | Action | Which values define the goal, feedback and final result? |
| Adjustable node setting | Parameter | Which value should the node load on its next start? |

## Inspect a measurement

Prepare **A** and **B** using [section 1 of Lesson 1.6](../01-environment/06-check-the-environment.md). Both terminals need the base ROS installation. In B, ask for the definition of the encoder message.

```console
$ ros2 interface show std_msgs/msg/Float64
# This was originally provided as an example message.
# It is deprecated as of Foxy
…
float64 data
```

The lines beginning with `#` are comments. The one field, `data`, is a floating-point number. The comments explain why this minimal teaching example is a poor description of a physical measurement.

Which fields would tell you the acquisition time, joint name and angle unit? Sketch a custom message that carries a timestamp and explicitly identifies the angle in radians. Explain why receiving a message at a particular time does not tell you exactly when the sensor sampled it.

## Reset and rotate a simulated robot

**A** — Start turtlesim. You should see one turtle facing right. Leave it running. In Docker look on the graphical desktop forwarded on port 6080.

```console
$ ros2 run turtlesim turtlesim_node
[INFO] […] [turtlesim]: Starting turtlesim with node name /turtlesim
[INFO] […] [turtlesim]: Spawning turtle [turtle1] at x=[5.544445], y=[5.544445], theta=[0.000000]
```

**B** — Look up the type of the service named `/reset`.

```console
$ ros2 service type /reset
std_srvs/srv/Empty
```

Inspect that type. The line `---` separates the request above from the response below. Here both are empty.

```console
$ ros2 interface show std_srvs/srv/Empty
---
```

Call the service. The braces describe an empty request. An empty response still tells you that the service replied. The scene may look the same if the turtle was already at its starting point.

```console
$ ros2 service call /reset std_srvs/srv/Empty "{}"
requester: making request: std_srvs.srv.Empty_Request()

response:
std_srvs.srv.Empty_Response()
```

You can also call it from **Plugins → Services → Service Caller** in rqt, as you will in [Lesson 3.7a](07a-rqt-panel.md).

**B** — Look up actions. The `-t` flag includes their types.

```console
$ ros2 action list -t
/turtle1/rotate_absolute [turtlesim/action/RotateAbsolute]
```

Send an absolute heading of 1.57 rad, about a quarter turn from the initial heading. Watch `remaining` change before the final result. Each goal has a different ID. The last digits may vary.

```console
$ ros2 action send_goal /turtle1/rotate_absolute turtlesim/action/RotateAbsolute "{theta: 1.57}" --feedback
…
Goal accepted with ID: …
Feedback:
  remaining: 1.5540000200271606
…
Result:
  delta: -1.568000316619873
Goal finished with status: SUCCEEDED
```

Repeat the reset call in B. Now the heading should visibly change. Stop turtlesim with **Ctrl+C in A**. Compare the lifetime of a velocity command, a reader offset and an active motion goal. Which of them could you cancel?

## Independent extension

Add a sample counter to the Python reader and reset it through a `std_srvs/srv/Trigger` service. Declare `std_srvs` in the reader manifest. Rebuild the two packages and source the overlay as in [Lesson 3.4](04-build-and-debug.md). Show the count before and after the reset, and confirm that the angle stream continues.

Then reverse the language roles. Write a Python source and a C++ reader that can each work with the corresponding original node. Test one publisher at a time. Locate the exact files changed through the workspace links. This example shows the first lines of a change to the original reader. Your diff will depend on your implementation.

```console
$ git -C "$LAB" --no-pager diff
diff --git a/examples/ros2_ws/src/mrs_reader/mrs_reader/reader.py b/examples/ros2_ws/src/mrs_reader/mrs_reader/reader.py
…
```

Check for new files as well, since an unstaged diff omits untracked files. [Review and commit](../01-environment/02d-first-exercise.md) the working extension on your exercise branch.

---

[Module contents](README.md) · [Course overview](../../README.md)
