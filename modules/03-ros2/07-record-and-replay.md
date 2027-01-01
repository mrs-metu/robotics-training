# 3.7 · Record, replay and measure

Run the launch file from lesson 3.5 in terminal A. Check that only one source publishes on `/angle_rad`. Prepare terminal B with the same ROS environment, including `source "$HOME/ros_ws/install/local_setup.bash"`. Bags go under the ignored `runs/` folder. Commit your code and observations separately from large binary recordings.

## Record the raw data

Use a fresh directory name each time. The recorder creates the final bag directory.

```bash
mkdir -p "$LAB/runs"
ros2 bag record -o "$LAB/runs/angles_01" /angle_rad
```

Once recording has started, wait about five seconds and press Ctrl+C in B. Inspect the finished bag.

```bash
ros2 bag info "$LAB/runs/angles_01"
```

Find the topic name, message type, duration and message count. A five-second capture at 10 Hz should contain roughly 50 samples. For a stream of evenly spaced samples, estimate its rate by dividing the number of intervals between samples by the elapsed time from the first to last sample.

## Separate recorded values from live settings

Stop the launch process in A. Start only the Python reader.

```bash
ros2 run mrs_reader reader
```

In a third graphical ROS terminal, open the raw data field in rqt_plot.

```bash
ros2 run rqt_plot rqt_plot /angle_rad/data
```

In B, play back the recorded topic.

```bash
ros2 bag play "$LAB/runs/angles_01" --topics /angle_rad
```

Compare the plotted values with the reader output. If the plot missed the start, play the same bag again. The offset from the launch file was a reader setting. You recorded only the raw topic. In B, change the live reader setting and replay the same data.

```bash
ros2 param set /angle_reader offset_rad 0.25
ros2 bag play "$LAB/runs/angles_01" --topics /angle_rad
```

Which trace changes? Explain how you could test two calibration settings against identical input data.

## Independent repeat

Close the running nodes and start with fresh terminals. Show the C++ source, CMake target, Python entry point, installed YAML parameter and live topic value. Change a connection, diagnose the resulting fault and restore the stream without reinstalling ROS. Reproduce one measurement from the bag and explain where its timestamp comes from.

---

[Module contents](README.md) · [Course overview](../../README.md)
