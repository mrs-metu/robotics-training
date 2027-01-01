# 3.7 · Record, replay and measure

A **bag** saves ROS messages and timing information so you can run an experiment again without its original source. You will record about five seconds of raw angles, then use the same measurements to test two reader settings.

Set up **A**, **B** and **C** as runtime terminals in [Lesson 3.4](04-build-and-debug.md). Keep the build terminal separate. B will store the bag under the Git-ignored `runs/` folder. Commit your code and observations separately from large recordings.

## Record the raw data

**A** — Start the [two-node launch file](05-parameters-and-launch.md). Leave it running. Watch for the quarter-radian correction at the zero position.

```console
$ ros2 launch mrs_reader angles.launch.py
…
[reader-2] [INFO] […] [angle_reader]: 0.2500 rad
[reader-2] [INFO] […] [angle_reader]: 1.8208 rad
…
```

**B** — Check that exactly one source publishes the data. If there are two, stop the extra source before recording.

```console
$ ros2 topic info /angle_rad
Type: std_msgs/msg/Float64
Publisher count: 1
Subscription count: 1
```

**B** — Enter the course folder and create `runs` if it is missing.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

```console
$ mkdir -p runs
(no output)
```

```console
$ cd runs
(no output)
```

Choose a fresh name for the recording. The recorder creates `angles_01` itself. If you have already used that name, change it in every command below.

```console
$ ros2 bag record -o angles_01 /angle_rad
…
[INFO] […] [rosbag2_recorder]: Subscribed to topic '/angle_rad'
…
```

Wait about five seconds after the subscription appears. Press **Ctrl+C in B** and wait for the prompt so the recorder can finish writing. Then read the summary. Your time, message count and file name can differ.

```console
$ ros2 bag info angles_01
Files:             angles_01_0.mcap
…
Storage id:        mcap
…
Duration:          4.900s
…
Messages:          50
Topic information: Topic: /angle_rad | Type: std_msgs/msg/Float64 | Count: 50 | Serialization Format: cdr
…
```

Find the topic name, message type, duration and message count in your output. The example contains 50 samples with **49 intervals** between them. Dividing 49 by 4.9 seconds gives 10 Hz. Estimate the rate of your own recording.

## Separate recorded values from live settings

**A** — Stop the launch process with **Ctrl+C**, which stops both nodes. Start only the Python reader. Its default offset is zero. It should wait quietly because you stopped the original publisher.

```console
$ ros2 run mrs_reader reader
(running silently)
```

**B** — Play back the recorded topic. The player becomes the publisher and exits when it reaches the end of the recording. Watch for angle readings in A. The example shows one line from the playback log.

```console
$ ros2 bag play angles_01 --topics /angle_rad
…
[INFO] […] [rosbag2_player]: Set rate to 1
…
```

**C** — Open the plot while playback is active. The final `data` selects the number inside each message. If the recording ends too soon, repeat the playback in B and select `/angle_rad/data` in the plot window. Keep the plot open.

```console
$ ros2 run rqt_plot rqt_plot /angle_rad/data
(running silently)
```

Compare the plotted values with the reader output. Replay as often as needed to see a full cycle. The file contains the raw topic. The 0.25 rad offset came from the launch file.

**B** — After playback ends, change the setting on the live reader.

```console
$ ros2 param set /angle_reader offset_rad 0.25
Set parameter successful
```

Predict the lowest value in the plot and the lowest reading in A, then play the same file again.

```console
$ ros2 bag play angles_01 --topics /angle_rad
…
[INFO] […] [rosbag2_player]: Set rate to 1
…
```

Which trace changes? Explain how you could test two calibration settings against identical input data. Close the plot in C and stop the reader with **Ctrl+C in A**. If playback is still running in B, let it finish or press **Ctrl+C** there too.

## Independent repeat

Close the running nodes and start with fresh terminals. Show the C++ source, CMake target, Python entry point, installed YAML parameter and live topic value. Change a connection, diagnose the resulting fault and restore the stream without reinstalling ROS. Reproduce one measurement from the bag and explain where its timestamp comes from.

---

[Module contents](README.md) · [Course overview](../../README.md)
