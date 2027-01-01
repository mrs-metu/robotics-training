# 4.9 · Ten-minute terminal demonstration

Choose one of the four simulated robots. Your goal is to change one quantity and show that a measured signal responds as you predicted.

| Arm | Mobile robot |
|---|---|
| ![Franka FR3](../../docs-assets/simulation/fr3.png) | ![Unitree Go1](../../docs-assets/simulation/go1.png) |
| **FR3** · Halve the reference speed for a fixed 0.15 rad move. Predict the ramp time. | **Go1** · Move the front-right hip and measure the foot relative to the trunk. |
| ![Universal Robots UR5e](../../docs-assets/simulation/ur5e.png) | ![Two-wheel car](../../docs-assets/simulation/diff_drive.png) |
| **UR5e** · Change the shoulder target and predict how the tool moves in the base frame. | **Car** · Widen the track and predict both wheel speeds for a turn. |

## Prepare the demonstration

Use your own computer and keep hardware drivers disconnected. Have a second example ready for a comparison of interfaces. Begin with fresh terminals and no processes running from a previous trial. Have your source files and recordings available. Work independently without an AI assistant or another person's command sequence. You may consult `--help` for command options.

| Time | What to demonstrate |
|---|---|
| 0–2 min | Load the correct environment and launch the simulator from the terminal. Show that the controller is active. |
| 2–4 min | Identify the command and measurement topics, their types, units, joint order and the nodes between them. Show one live sample. |
| 4–7 min | Locate the requested operation in the code. Predict the effect of a new target or setting, then apply the change. |
| 7–10 min | Verify the prediction with a fresh measurement. If the result differs, choose and explain the first diagnostic test. |

**Show the code behind the result.** Trace FR3 joint 4 to its limits, explain why the UR5e actuator name differs from its joint name, locate the Go1 floating-base offset, or predict the wheel references after a change in track width. Show your exercise branch and a single commit that reproduces a result. Be ready to point to the exact class and operation within seconds.

**Rehearse once.** Close your terminals, restart the system and use a target you have not tried before. Can you explain the difference between the requested goal, an intermediate command and the measured angle by pointing to one example of each?

---

[Module contents](README.md) · [Course overview](../../README.md)
