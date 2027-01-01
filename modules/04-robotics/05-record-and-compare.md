# 4.5 · Record and compare two FR3 responses

Predict the time needed to ramp from 0 to 0.15 rad at 0.30 rad/s. Record what the motor actually does. Use the same target in both runs.

![The FR3 arm used in the recording. The first joint turns the whole upper arm around its vertical base axis.](../../docs-assets/simulation/fr3.png)

*Follow the mounting point on the right. Both trials end at the same base angle. Only the time taken to get there changes.*

![Measured FR3 joint 1 response from the course C++ simulator and external ROS 2 controller](../../docs-assets/simulation/fr3-trace.png)

*In a recorded ROS 2 run the reference reached 0.15 rad in 0.499 s. The measured angle reached 90% of the target at 0.571 s. The observer compares the latest received command with each new measurement. Scheduling and transport affect these times.*

## Record from a fresh start

Prepare five [ROS terminals](02-reference-simulation.md#prepare-every-run-terminal). Keep hardware drivers disconnected. Start all five in `~/git/robotics_tutorials`. One process stays open in each of A, B, C and D. Terminal E sends a single target.

### A · Start from the reset pose

Start the simulator and its external controller. Your process IDs will differ. For a live view of the wrist, append `viewer:=true`.

```console
$ ros2 launch examples/robotics/bench.launch.py
…
[INFO] [simulator-1]: process started with pid [26]
[INFO] [controller-2]: process started with pid [28]
[INFO] [robot_state_publisher-3]: process started with pid [30]
…
```

### B · Keep the original ROS messages

Make a folder for the recordings.

```console
$ mkdir -p runs
(no output)
```

A **bag** stores messages and timestamps for later inspection. Choose a new bag name for every run. Here `-o` gives the output directory. The remaining arguments name the five topics we want to record.

```console
$ ros2 bag record -o runs/fr3-fast /fr3/target /fr3/command /fr3/joint_states /fr3/command_fresh /fr3/base_pose
…
[INFO] […] [rosbag2_recorder]: Subscribed to topic '/fr3/joint_states'
…
```

Leave the recorder running. The `target` topic may only appear when E starts publishing.

### C · Keep a table of measurements

The [named-joint observer](../../examples/robotics/track.py) only subscribes. Once a command is available, it writes one row per measurement. Each row contains elapsed receipt time, the latest command, the measured position and their difference.

The `>` symbol directs the rows into a file. It replaces an existing file of that name. Choose a fresh run folder if you already have measurements to keep.

```console
$ python3 examples/robotics/track.py fr3 fr3_joint1 > runs/fast.csv
(No rows appear here. The observer writes fast.csv until you press Ctrl+C.)
```

### D · Identify the joint before plotting it

Read a single message. The first element of a list is at index `0`.

```console
$ ros2 topic echo /fr3/joint_states --once
…
name:
- fr3_joint1
- fr3_joint2
…
```

Check that `fr3_joint1` appears first in the command too.

```console
$ ros2 topic echo /fr3/command --once
…
name:
- fr3_joint1
- fr3_joint2
…
```

On a graphical desktop, open the plot and leave it running. The quotes keep Bash from treating `[0]` as a filename pattern. On a headless machine, continue with E and use the saved CSV files below.

```console
$ ros2 run rqt_plot rqt_plot '/fr3/command/position[0]' '/fr3/joint_states/position[0]'
(The plot window opens. Both traces begin near zero.)
```

### E · Send one target

Wait until the recorder and observer are running. The `-w 2` option waits for two subscribers on the target topic so that both the controller and recorder can receive this single message.

```console
$ ros2 topic pub --once -w 2 /fr3/target sensor_msgs/msg/JointState '{name: [fr3_joint1], position: [0.15]}'
publisher: beginning loop
publishing #1: sensor_msgs.msg.JointState(… name=['fr3_joint1'], position=[0.15], velocity=[], effort=[])
```

If the publisher keeps waiting, check that the controller in A is running and that B has subscribed to `/fr3/target`. Watch which trace reaches the target first. Allow several seconds for the joint to settle. Stop C, B, D and finally A with Ctrl+C. Wait for B to finish closing the bag.

### Check the evidence

In E, look for all five topics and one target message. The lines below are excerpts. Keep the bag even if the plot looks correct. It contains the original messages and timestamps.

```console
$ ros2 bag info runs/fr3-fast
…
Storage id:        mcap
…
Topic: /fr3/target | Type: sensor_msgs/msg/JointState | Count: 1 | Serialization Format: cdr
…
```

Check that the CSV contains a header and at least one row. Your first timestamp and measurements will differ.

```console
$ head -n 2 runs/fast.csv
elapsed_s,command,measured,error
1.7319534750004095,0.0,-1.8047357820053916e-07,1.8047357820053916e-07
```

## Change one parameter

In [fr3.yaml](../../robots/mrs_models/fr3.yaml) change `speed` from `0.30` to `0.15`. Keep the target at 0.15 rad. Predict how long the reference will now take to reach it.

Open a fresh build terminal with the Python virtual environment inactive.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Rebuild the packages.

```console
$ bash tools/build_robots.sh
…
Summary: 5 packages finished [8.2s]
Source this in every ROS terminal after the Jazzy underlay: /home/ada/ros_ws/install/local_setup.bash
```

Repeat the launch in A. Before recording, check the value the running controller sees from E.

```console
$ ros2 param get /fr3/controller speed
Double value is: 0.15
```

Start a separate bag in B.

```console
$ ros2 bag record -o runs/fr3-slow /fr3/target /fr3/command /fr3/joint_states /fr3/command_fresh /fr3/base_pose
…
[INFO] […] [rosbag2_recorder]: Subscribed to topic '/fr3/joint_states'
…
```

Save the new measurements in C under a different filename.

```console
$ python3 examples/robotics/track.py fr3 fr3_joint1 > runs/slow.csv
(No rows appear here. The observer writes slow.csv until you press Ctrl+C.)
```

Repeat D and E using the same target. After stopping all four processes, check the second bag.

```console
$ ros2 bag info runs/fr3-slow
…
Topic: /fr3/target | Type: sensor_msgs/msg/JointState | Count: 1 | Serialization Format: cdr
…
```

## Compare the two runs

[compare_fr3.py](../../tools/compare_fr3.py) measures both times from the first positive reference. The ramp ends when the reference reaches 0.14999 rad. The 90% time ends when the measured angle reaches 0.135 rad. Peak error is the largest absolute difference between command and measurement in the file.

```console
$ python3 tools/compare_fr3.py runs
fast  ramp 0.499 s  90% measured 0.571 s  peak error 0.03267 rad
slow  ramp 1.001 s  90% measured 1.014 s  peak error 0.01725 rad
```

These are two recorded examples. Did halving the speed double your ramp duration? Which run had the smaller peak error? If a threshold is never reached, inspect the topic names, the first and last CSV rows and the active speed. Keep the change in a commit on your exercise branch. Restore the nominal speed for later comparisons.

## Replay only the observations

Confirm that the simulator and controller are closed. Reopen the plot in D for the measured joint alone.

```console
$ ros2 run rqt_plot rqt_plot '/fr3/joint_states/position[0]'
(The plot window opens and waits for messages.)
```

In E, select just the recorded joint measurements. Watch the trace in D.

```console
$ ros2 bag play runs/fr3-fast --topics /fr3/joint_states
…
[INFO] […] [rosbag2_player]: Playback until timestamp: -1
…
```

Explain why replaying a bag containing commands while a driver is listening could move a device.

[ROS 2 Jazzy guide to recording and playback](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html)

---

[Module contents](README.md) · [Course overview](../../README.md)
