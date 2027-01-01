# 3.5 · Start both nodes with a parameter file

The standalone reader starts with zero offset. The supplied launch file starts it with a correction of 0.25 rad. Trace how that value gets from disk to the callback.

| File | What to inspect |
|---|---|
| [reader.yaml](../../examples/ros2_ws/src/mrs_reader/config/reader.yaml) | The key `angle_reader` matches the node name. Find `offset_rad` under `ros__parameters`. |
| [angles.launch.py](../../examples/ros2_ws/src/mrs_reader/launch/angles.launch.py) | Locate the installed package with `get_package_share_path`. Find which of the two nodes receives the file. |
| [setup.py](../../examples/ros2_ws/src/mrs_reader/setup.py) | Follow the `glob` import and both `data_files` entries for launch and YAML files. |
| [package.xml](../../examples/ros2_ws/src/mrs_reader/package.xml) | Find the runtime dependencies on `mrs_source`, `ament_index_python`, `launch`, `launch_ros` and `ros2launch`. |

Recreate the launch and YAML files in your scratch package. Add their installation entries alongside the existing resource marker and package manifest. Declare each runtime dependency once, before the export section.

## Run the supplied example

Stop any standalone source and reader. Repeat the two-package build from [Lesson 3.4](04-build-and-debug.md). Prepare two fresh runtime terminals with the base ROS environment and `source "$HOME/ros_ws/install/local_setup.bash"`.

In A, start the system.

```bash
ros2 launch mrs_reader angles.launch.py
```

In B, check the active parameter and locate the installed configuration.

```bash
ros2 param get /angle_reader offset_rad
ros2 pkg prefix --share mrs_reader
cat "$(ros2 pkg prefix --share mrs_reader)/config/reader.yaml"
```

Expect **0.25 rad**. Check that the zero-tick sample prints as `0.2500 rad`. Change the value at runtime, stop the launch process with Ctrl+C and start it again. Which value returns?

![The reader reports 0.25 rad more at every encoder position when launched with the supplied YAML file.](../../docs-assets/ros2/reader-offset.png)

*One cycle from each of two recorded ROS 2 runs, aligned at the source's zero-tick position. The bars show the values printed by the reader. At 2,048 ticks, for example, the reading changes from 3.1416 to 3.3916 rad. Which value should you see on the raw topic?*

## Introduce a configuration error

Stop A. Temporarily misspell the top-level node name in the supplied YAML file. Rebuild, launch and query the parameter. When the node name does not match, the reader keeps its declared default. Restore the correct name, rebuild and verify 0.25 rad again.

**Self-check.** Explain why the executable can start successfully even when the correction is wrong.

---

[Module contents](README.md) · [Course overview](../../README.md)
