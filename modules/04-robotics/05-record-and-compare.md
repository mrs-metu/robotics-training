# 4.5 · Record and compare two FR3 responses

Predict the time needed to ramp from 0 to 0.15 rad at 0.30 rad/s. Record what the motor actually does. Use the same target in both runs.

![Measured FR3 joint 1 response from the course C++ simulator and external ROS 2 controller](../../docs-assets/simulation/fr3-trace.png)

*In a recorded ROS 2 run the reference reached 0.15 rad in 0.499 s. The measured angle reached 90% of the target at 0.571 s. The observer compares the latest received command with each new measurement. Scheduling and transport affect these times.*

## Record from a fresh start

Prepare four [ROS terminals](02-reference-simulation.md). Start each process in its own terminal. In A launch the FR3 at its reset pose.

```bash
ros2 launch "$LAB/examples/robotics/bench.launch.py"
```

In B record the complete experiment. Choose a new bag name for each run.

```bash
mkdir -p "$LAB/runs"
ros2 bag record -o "$LAB/runs/fr3-fast" /fr3/target /fr3/command \
  /fr3/joint_states /fr3/command_fresh /fr3/base_pose
```

In C start the [named-joint observer](../../examples/robotics/track.py). It only subscribes. It uses elapsed receipt time and outputs one CSV row for each measurement once a command is available.

```bash
python3 "$LAB/examples/robotics/track.py" fr3 fr3_joint1 > "$LAB/runs/fast.csv"
```

In D inspect `ros2 topic echo /fr3/joint_states --once`. Verify that index 0 belongs to `fr3_joint1`, then plot the command and measurement together.

```bash
ros2 run rqt_plot rqt_plot /fr3/command/position[0] /fr3/joint_states/position[0]
```

Leave rqt open. In a fifth prepared shell send the target once.

```bash
ros2 topic pub --once /fr3/target sensor_msgs/msg/JointState \
  "{name: [fr3_joint1], position: [0.15]}"
```

Wait for the measured position to settle. Stop C, B, D and finally A with Ctrl+C. Check `ros2 bag info "$LAB/runs/fr3-fast"`. Keep the bag even if a plot looks correct. It contains the original messages and timestamps.

## Change one parameter

In [fr3.yaml](../../robots/mrs_models/fr3.yaml) change `speed` from 0.30 to 0.15. Rebuild in a fresh build shell with `bash "$LAB/tools/build_robots.sh"` and launch again. Confirm the active value with `ros2 param get /fr3/controller speed`. Repeat the sequence with `fr3-slow` and `slow.csv`. Compare ramp duration and peak absolute error.

```bash
"$LAB/.venv/bin/python" - "$LAB/runs" <<'PY'
from pathlib import Path
import sys
import numpy as np
for label in ("fast", "slow"):
    t, ref, q, err = np.loadtxt(Path(sys.argv[1]) / (label + ".csv"),
                                delimiter=",", skiprows=1).T
    start = t[ref > 0][0]
    print(label, "ramp (s)", t[ref >= 0.14999][0] - start,
          "90% measured (s)", t[q >= 0.135][0] - start,
          "peak error (rad)", np.max(np.abs(err)))
PY
```

If a threshold is never reached, inspect the topic names, the first and last CSV rows and the active speed. Keep the change in a commit on your exercise branch. Restore the nominal speed for later comparisons.

**Replay only the observations.** Close the simulator and controller, reopen rqt and run `ros2 bag play "$LAB/runs/fr3-fast" --topics /fr3/joint_states`. Explain why replaying a bag containing commands on an active control domain could move a device.

---

[Module contents](README.md) · [Course overview](../../README.md)
