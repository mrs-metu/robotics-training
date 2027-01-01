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

Stop any standalone source and reader with **Ctrl+C**. Repeat the two-package build in the build terminal from [Lesson 3.4](04-build-and-debug.md). Follow its **Run in three terminals** setup for A and B only. Check that each can find the installed reader. Leave both at a prompt.

**A** — Start the system. The launch file starts both programs, so leave this terminal running. The process IDs, timestamps and first angle may differ.

```console
$ ros2 launch mrs_reader angles.launch.py
…
[INFO] [angle_source-1]: process started with pid [428]
[INFO] [reader-2]: process started with pid [430]
[reader-2] [INFO] […] [angle_reader]: 0.2500 rad
[reader-2] [INFO] […] [angle_reader]: 1.8208 rad
…
```

**B** — Ask the running node for the active value. If you see `Node not found`, wait a few seconds for discovery and try again.

```console
$ ros2 param get /angle_reader offset_rad
Double value is: 0.25
```

**B** — Locate the installed resources. Find the two occurrences of `mrs_reader`. The first names the installation folder, the second names the package inside `share`.

```console
$ ros2 pkg prefix --share mrs_reader
/home/ada/ros_ws/install/mrs_reader/share/mrs_reader
```

Use the path from your own terminal. In a standard workspace `~` replaces your home folder.

```console
$ cat ~/ros_ws/install/mrs_reader/share/mrs_reader/config/reader.yaml
angle_reader:
  ros__parameters:
    offset_rad: 0.25
```

Compare the setting with the active value. Find the zero-tick reading in A. It should print `0.2500 rad`.

![The reader reports 0.25 rad more at every encoder position when launched with the supplied YAML file.](../../docs-assets/ros2/reader-offset.png)

*One cycle from each of two recorded ROS 2 runs, aligned at the source's zero-tick position. The bars show the values printed by the reader. At 2,048 ticks, for example, the reading changes from 3.1416 to 3.3916 rad. Which value should you see on the raw topic?*

**B** — Change just the running reader. What will the zero-tick reading show now?

```console
$ ros2 param set /angle_reader offset_rad 0.1
Set parameter successful
```

Look for `0.1000 rad` in A. Stop the launch process with **Ctrl+C in A**, wait for both programs to exit and press **↑** then Enter to launch again. In B repeat the parameter query. Which value returns? Did the file on disk change?

## Introduce a configuration error

Stop A. In the course [source YAML file](../../examples/ros2_ws/src/mrs_reader/config/reader.yaml), change only `angle_reader` to `angle_reder`. Keep the colon and indentation. Save, rebuild in the build terminal, then launch in A again. Query the parameter in B.

```console
$ ros2 param get /angle_reader offset_rad
Double value is: 0.0
```

When the node name does not match, the reader keeps its declared default. Stop A, restore the correct name, rebuild and verify 0.25 rad again. Stop A with **Ctrl+C** before continuing.

**Self-check.** Explain why the executable can start successfully even when the correction is wrong.

---

[Module contents](README.md) · [Course overview](../../README.md)
