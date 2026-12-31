# 4.3 · Add an external feedback node

Keep the reference simulation running. Open [track.py](../../examples/robotics/track.py) and trace one measurement from `read_state` to `update`. The outer loop sends position setpoints to the existing position controller. The inner controller handles actuation.

Every 0.05 s the tracker calculates each error as target minus measured angle. It adds 25% of that error to the measured angle, limiting each increment to ±0.03 rad. It publishes the two new absolute setpoints and the larger absolute error.

**Predict the first command.** With a measured pose of [0.0, 0.0] rad and the default target [0.40, −0.30] rad, which joint increments reach the limit? Work out the two setpoints before running the node. Your own starting pose may differ after Section 4.2.

## Terminal C · Run the tracker

Use the system interpreter with the virtual environment inactive.

```bash
/usr/bin/python3 "$LAB/examples/robotics/track.py"
```

## Terminal B · Observe the response

```bash
ros2 topic echo /max_error_rad --once
ros2 param set /tracker target "[-0.20, 0.35]"
ros2 topic echo /max_error_rad
```

Stop the echo with Ctrl+C. Verify the final positions using `ros2 topic echo /joint_states --once`. If the error stays high, inspect the measured joint names, the subscriber to the command topic and the active controller. If there is no error stream, check input freshness and parameters.

## Explain the safeguards

- Find the 20 Hz timer and the line that limits each proposed increment. A limit relative to the current measurement does not guarantee a physical speed limit.
- Find the two target checks and the gain check. The example expects two targets within ±0.50 rad and a gain greater than zero and at most one. An invalid value prevents this loop from publishing.
- Locate the measurement timeout. If a valid sample has not arrived for 0.25 s, new commands cease. The timer checks local receipt time. A delayed sample can still appear fresh when received.

The inner controller may continue holding its last setpoint. This example is for simulation only. A pause in publication does not implement a hardware stop.

---

[Module contents](README.md) · [Course overview](../../README.md)
