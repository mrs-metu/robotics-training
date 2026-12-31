# 4.5 · Record and compare a step response

Start the combined system from Section 4.4 and allow it to settle at [0.40, −0.30] rad. Keep that terminal open. Use separate ROS terminals for plotting, recording and changing parameters.

## Watch the error

```bash
ros2 run rqt_plot rqt_plot
```

Add `/max_error_rad/data` to the plot. Identify which signal represents the final target, which contains intermediate setpoints and which contains the measured angles.

## Record one trial

Choose a new directory for each recording. The recorder creates the final directory itself.

```bash
mkdir -p "$LAB/runs"
ros2 bag record -o "$LAB/runs/step_01" /joint_states \
  /position_controller/commands /max_error_rad /parameter_events
```

After the recorder has subscribed, use another terminal to issue the step.

```bash
ros2 param set /tracker target "[-0.40, 0.30]"
ros2 param get /tracker target
```

Write the target, gain and change time in your experiment notes. Record at least ten seconds after the change. Press Ctrl+C in the recorder terminal only. Check the duration, message types and counts.

```bash
ros2 bag info "$LAB/runs/step_01"
```

Stop all live nodes, including the simulator and tracker. Reopen the plot and play only the measurement and error topics. This prevents recorded commands from reaching a controller.

```bash
ros2 bag play "$LAB/runs/step_01" --topics /joint_states /max_error_rad
```

## Compare two gains

Stop playback. Repeat the experiment from the same initial target and measured pose. Set the gain before recording each trial and use separate bag directories under `$LAB/runs/`.

| Trial | Command before the target step | Bag name |
|---|---|---|
| A | `ros2 param set /tracker gain 0.10` | `gain_010` |
| B | `ros2 param set /tracker gain 0.40` | `gain_040` |

Find the first interval after the target change in which the maximum absolute error remains below 0.02 rad for at least 0.5 s. Report the time from the step to the **start** of this interval. Flag missing samples or a trial that never settles. Explain why both runs may look similar while the 0.03 rad increment limit is active.

**Choose a clock.** For a first estimate use bag receipt times for both the target parameter event and the error samples. Filter parameter events to the tracker's target change. A `Float64` error message has no source timestamp. For a precise comparison, add a stamped message that records the target change and error using the same clock. State whether you used recording time or simulation time. Avoid subtracting timestamps from different clocks.

---

[Module contents](README.md) · [Course overview](../../README.md)
