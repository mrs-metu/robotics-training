# 4.4 · Start the simulator and tracker together

Stop the tracker and simulator you started separately. Open [bench.launch.py](../../examples/robotics/bench.launch.py). Find the installed demo launch file and the path to the adjacent [track.py](../../examples/robotics/track.py). The launcher uses `IncludeLaunchDescription` for the simulator and `ExecuteProcess` for the standalone tracker. It runs independently of your Module 3 packages.

## Start from one terminal

```bash
ros2 launch "$LAB/examples/robotics/bench.launch.py"
```

For a headless run, append `headless:=true`. Trace how the launcher forwards this argument to the included demo. Start only one instance.

## Check from another terminal

```bash
ros2 node info /tracker
ros2 topic info -v /position_controller/commands
ros2 control list_controllers
ros2 topic echo /max_error_rad --once
```

Confirm that the tracker is the only publisher on the command topic and that the position controller is active. Both processes can start before any state messages are available. Find the condition that prevents the tracker from issuing a command during startup.

## Make the controller installable

1. Record the original target, gain and steady response.
2. Follow the Module 3 package workflow to move the tracker into your own `ament_python` package. Keep the original working example available for comparison.
3. Register a console entry point and install the launch and parameter files. Move `target` and `gain` into a YAML file under the correct node name.
4. Replace `ExecuteProcess` in your copy with a `launch_ros.actions.Node` action that uses your installed executable and YAML parameters.
5. Build, source the overlay in a fresh ROS terminal and launch your package. Confirm both parameter values with `ros2 param get`. Repeat the same motion and compare the measured response.

**Check yourself.** Demonstrate that you can start the installed package from outside the source directory. If it succeeds only in the original working directory, inspect how your launch file locates installed resources.

---

[Module contents](README.md) · [Course overview](../../README.md)
