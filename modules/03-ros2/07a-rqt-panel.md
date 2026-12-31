# 3.7a · Build an operator panel in rqt

**Goal** · Send a command to a simulated robot, see its measured heading change and save the controls and plot as a reusable layout. This lab uses the plugins installed in [Lesson 1.5](../01-environment/05-install-ros.md).

## Start a clean simulation

Stop earlier nodes and bag playback. Open three [prepared ROS terminals](../01-environment/06-check-the-environment.md) in the same environment. In Docker, open the graphical desktop forwarded on port 6080.

| Terminal | Command | Check |
|---|---|---|
| A | `ros2 run turtlesim turtlesim_node` | A single turtle faces right. |
| B | `ros2 interface show turtlesim/srv/TeleportAbsolute` | Find the three request fields. |
| B | `ros2 interface show turtlesim/msg/Pose` | Find the field that reports heading. |
| B | `mkdir -p "$LAB/runs" && echo "$LAB/runs"` | Keep this path for the layout file. |
| C | `rqt` | The main window opens. |

## Connect a control and a display

1. Select **Plugins → Services → Service Caller**. Choose `/turtle1/teleport_absolute`. Double-click the **Expression** cells and set `x` to `5.0`, `y` to `5.0` and `theta` to `1.57`. Wait before pressing **Call**.
2. Open **Plugins → Visualization → Plot** beside the controls. Enter `/turtle1/pose/theta` and press **+**. Check for a horizontal trace near zero. If a plugin is missing, close rqt and run `rqt --force-discover`.
3. Predict the new heading in degrees. Press **Call** once. Look for an upward-facing turtle and a step to about 1.57 rad. In B, run `ros2 topic echo /turtle1/pose --once` to verify the result independently.
4. Change only `theta` to `-1.57` and call again. Then select `/reset` and press **Call**. Explain both steps in the plot. Reselect the teleport service.

## Save and reopen your layout

Drag the plugin title bars to arrange them side by side. Select **Perspectives → Export**. Save `turtle.perspective` in the absolute directory printed in B. Close rqt, leave the simulator running and reopen the file in C.

```bash
rqt --perspective-file "$LAB/runs/turtle.perspective"
```

Verify the controls and plot. Recheck the selected service and values before sending commands. A perspective stores the interface layout. The simulator supplies the live robot state.

**Independent check.** Add `/turtle1/pose/x` to the plot. Change only the requested x coordinate. Which trace should stay flat? Stop turtlesim and close rqt when finished.

**Jazzy references** · [Turtlesim and rqt](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Introducing-Turtlesim/Introducing-Turtlesim.html) · [TeleportAbsolute](https://docs.ros.org/en/jazzy/p/turtlesim/srv/TeleportAbsolute.html) · [Service Caller](https://index.ros.org/p/rqt_service_caller/#jazzy) · [Plot](https://index.ros.org/p/rqt_plot/#jazzy)

---

[Module contents](README.md) · [Course overview](../../README.md)
