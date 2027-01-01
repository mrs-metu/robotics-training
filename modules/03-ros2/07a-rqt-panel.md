# 3.7a · Build an operator panel in rqt

**Goal** · Send a command to a simulated robot, see its measured heading change and save the controls and plot as a reusable layout. This lab uses the plugins installed in [Lesson 1.5](../01-environment/05-install-ros.md).

## Start a clean simulation

Stop earlier nodes and bag playback. Open three [prepared ROS terminals](../01-environment/06-check-the-environment.md) in the same environment. In Docker, open the graphical desktop forwarded on port 6080.

**A** — Start the simulator. Leave it running. The turtle should face right.

```console
$ ros2 run turtlesim turtlesim_node
[INFO] […] [turtlesim]: Starting turtlesim with node name /turtlesim
[INFO] […] [turtlesim]: Spawning turtle [turtle1] at x=[5.544445], y=[5.544445], theta=[0.000000]
```

**B** — Inspect the service that can place the turtle at a chosen position and heading. Identify the three numbers you will send. The empty section after `---` means there are no response fields.

```console
$ ros2 interface show turtlesim/srv/TeleportAbsolute
float32 x
float32 y
float32 theta
---
```

Inspect the message reporting the current state. Which field gives the heading in radians? Which fields would change if the turtle were moving forward?

```console
$ ros2 interface show turtlesim/msg/Pose
float32 x
float32 y
float32 theta
float32 linear_velocity
float32 angular_velocity
```

Make a directory for your saved layout.

```console
$ mkdir -p "$LAB/runs"
(no output)
```

Keep the full path visible in B. Your username may differ.

```console
$ echo "$LAB/runs"
/home/ada/git/robotics-training/runs
```

**C** — Open rqt, a window where you can arrange several ROS tools called **plugins**. Some systems also print startup messages. Leave the window open.

```console
$ rqt
(running silently)
```

## Connect a control and a display

1. Select **Plugins → Services → Service Caller**. Choose `/turtle1/teleport_absolute`. Double-click the **Expression** cells and set `x` to `5.0`, `y` to `5.0` and `theta` to `1.57`. Wait before pressing **Call**.
2. Open **Plugins → Visualization → Plot** beside the controls. Enter `/turtle1/pose/theta` and press **+**. Check for a horizontal trace near zero.
3. Predict the new heading in degrees. Press **Call** once. Look for an upward-facing turtle and a step to about 1.57 rad.

**Only if a plugin is missing**, close rqt, then ask it to look for installed plugins again in C. Reopen the controls and plot.

```console
$ rqt --force-discover
(running silently)
```

**B** — Check the pose independently of the plot. The extra digits in the angle are a consequence of storing it as a `float32`.

```console
$ ros2 topic echo /turtle1/pose --once
x: 5.0
y: 5.0
theta: 1.5700000524520874
linear_velocity: 0.0
angular_velocity: 0.0
---
```

In the Service Caller change only `theta` to `-1.57` and call again. Then select `/reset` and press **Call**. Explain both steps in the plot. Reselect the teleport service.

## Save and reopen your layout

Drag the plugin title bars to arrange them side by side. Select **Perspectives → Export**. Save `turtle.perspective` in the absolute directory printed in B. Close rqt, leave the simulator running and reopen the file in C.

```console
$ rqt --perspective-file "$LAB/runs/turtle.perspective"
(running silently)
```

Verify the controls and plot. Recheck the selected service and values before sending commands. A perspective stores the interface layout. The simulator supplies the live robot state.

**Independent check.** Add `/turtle1/pose/x` to the plot. Change only the requested x coordinate. Which trace should stay flat? Close rqt and press **Ctrl+C in A** to stop turtlesim when finished.

**Jazzy references** · [Turtlesim and rqt](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html) · [TeleportAbsolute](https://docs.ros.org/en/jazzy/p/turtlesim/srv/TeleportAbsolute.html) · [Service Caller](https://index.ros.org/p/rqt_service_caller/#jazzy) · [Plot](https://index.ros.org/p/rqt_plot/#jazzy)

---

[Module contents](README.md) · [Course overview](../../README.md)
