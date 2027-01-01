# 4.6 · Measure the torque holding up an FR3 arm

How can an arm that is barely moving report **26 N·m** of actuator torque? Measure the second FR3 joint, reconstruct its torque from one message and change the arm posture to test your calculation. Then isolate a different force law on a single magnetic rotor.

![FR3 extended at its home pose. The second joint supports the links and wrist hanging to one side.](../../docs-assets/simulation/fr3.png)

*The first joint turns the arm around a vertical axis. The second tilts the upper arm. Which one must provide the larger torque against gravity in this pose?*

## Measure a nearly stationary joint

Use the [run-terminal setup](02-reference-simulation.md#prepare-every-run-terminal) in A and B. Keep the virtual environment inactive and hardware disconnected. In **A**, start a fresh FR3 simulation. Omit `viewer:=true` on a headless computer.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=true viewer:=true
…
[INFO] [simulator-1]: process started …
[INFO] [controller-2]: process started …
…
```

**B** · Read the motor references. Find `fr3_joint2`, then find the corresponding entry in `position`.

```console
$ ros2 topic echo /fr3/command --once
…
name:
- fr3_joint1
- fr3_joint2
…
position:
- 0.0
- 0.0
…
```

Wait a few seconds. Read the **second entry** in each array from one state message. The three arrays hold position in rad, velocity in rad/s and actuator torque in N·m. This excerpt rounds the numbers from a recorded run.

```console
$ ros2 topic echo /fr3/joint_states --once
…
position:
- -1.83e-09
- 0.00577908
…
velocity:
- 5.31e-09
- 0.00013383
…
effort:
- 5.87e-06
- -26.0661
…
```

Open `~/.cache/mrs_models/fr3/fr3.xml`. Find `fr3_joint2` inside `<actuator>`. The downloaded model assigns the low-level motor a position gain of 4,500 and a velocity gain of 450. For this joint, before clipping at ±87 N·m, the applied torque is

$$
\tau = 4500(q_{\mathrm{ref}}-q)-450\omega .
$$

Read $q_{\mathrm{ref}}$ from the command and $q$ and $\omega$ from the position and velocity in the state message. Substitute the sample. The position error contributes −26.006 N·m. The velocity term adds about −0.060 N·m. Their sum agrees with the actuator effort. At steady state the servo needs a position error to oppose gravity. Friction can also support part of the load. The reported effort is the actuator contribution, separate from gravity and friction.

Find the division of work in the code. [Posture::advance](../../robots/mrs_control/policy.hpp) sets a reference in the external controller. The MJCF defines the motor. [Plant::read](../../robots/mrs_sim/plant.hpp) reads `qfrc_actuator` at the joint’s velocity index. [Simulator::publish](../../robots/mrs_sim/sim.cpp) copies the result into `effort`.

## Change the load on the shoulder

**B** · Give only the second joint a new target. Watch the wrist move.

```console
$ ros2 topic pub --once /fr3/target sensor_msgs/msg/JointState "{name: [fr3_joint2], position: [0.15]}"
publisher: beginning loop
publishing #1: … name=['fr3_joint2'], position=[0.15] …
```

Let the arm settle. Use the Up arrow to repeat the command and state checks. Compare with these recorded values. Use the actual numbers from your own state message for the calculation.

| Quantity for joint 2 | Home | After the move |
|---|---:|---:|
| Final reference (rad) | 0.0000 | 0.1500 |
| Measured angle (rad) | 0.00578 | 0.15695 |
| Actuator torque (N·m) | −26.07 | −31.28 |

Why did the magnitude increase? If your result has the opposite sign, check the order of the subtraction and which joint you read. Stop A with **Ctrl+C**.

## Isolate the effect of a magnetic torque

A real arm combines many contributions to joint torque. To check a new term before adding it to a robot, use the [single-axis rotor](../../examples/robotics/magnet.py). Find its hinge, angular encoder and applied torque. This standalone Python test has no controller and needs no ROS nodes.

## Predict the first step

A dipole rotates with a shaft about +z. At rest the dipole points along +x and the field points along +y. Gravity is disabled. The shaft inertia is 0.0001 kg·m², the dipole moment is 0.1 A·m² and the field is 0.01 T. The field angle is measured from +x.

$$
\tau_z = mB\sin(\phi-q)-c\omega|\omega|,
\qquad \alpha = \tau_z/I.
$$

Here **ω** is the shaft speed in rad/s, **c** is the drag coefficient and **α** is the angular acceleration. At zero angle and speed, the torque is +0.001 N·m. The initial acceleration should be +10 rad/s². Check the sign by applying the right-hand rule to the magnetic moment and field.

## Test the rotor three ways

Open a fresh terminal in `~/git/robotics_tutorials` and activate the course Python environment.

```console
$ source .venv/bin/activate
(no output)
```

**Run 1.** Use the default field and drag. Compare the first number with your predicted angular acceleration in rad/s². The script runs to completion, prints three lines and returns to the prompt. Your final digits may differ.

```console
$ python examples/robotics/magnet.py
initial acceleration 10.0
encoder [rad] 2.552729760127693
peak absolute angle over 1 s [rad] 2.552729760127693
```

**Run 2.** Switch off the field. With zero initial speed, what torque could start the motion?

```console
$ python examples/robotics/magnet.py --field 0
initial acceleration 0.0
encoder [rad] 0.0
peak absolute angle over 1 s [rad] 0.0
```

**Run 3.** Start again with the default field and double the drag coefficient. Look for the value that stays the same as Run 1 and the values that change.

```console
$ python examples/robotics/magnet.py --drag 0.00004
initial acceleration 10.0
encoder [rad] 2.296655277607934
peak absolute angle over 1 s [rad] 2.296655277607934
```

Leave the virtual environment when you finish. The `(.venv)` prefix should disappear.

```console
$ deactivate
(no output)
```

Each run starts from rest and integrates 1,000 steps of 0.001 s. The final `mj_forward` refreshes the encoder reading at the last integrated pose.

![MuJoCo rotor poses at 0, 0.623 and 1.000 s. The dipole swings counterclockwise past the upward field direction.](../../docs-assets/simulation/rotor-poses.png)

*MuJoCo renders of the default run. The dial, orange dipole marker and field arrow are visual aids. At 0.623 s the dipole has just passed alignment with the field and is still rotating at 3.68 rad/s. This explains the overshoot.*

| Run | Prediction or numerical check |
|---|---|
| Default | Initial acceleration of 10 rad/s² and an encoder reading near 2.553 rad after 1 s |
| Field off | No motion from zero angle and zero speed |
| Twice the default drag | The initial acceleration stays the same. Compare the peak absolute angle during the first second. |

**Extend the experiment.** Increase the duration to observe several oscillations. Record time and angle under the course `runs/` folder and compare successive peaks relative to the field direction. Explain why the drag term must reverse sign when angular velocity changes sign. These parameters describe a simplified model. Calibration against a physical rotor would require measurements.

![Shaft angle over six seconds. Doubling drag reduces overshoot, and turning the field off leaves the shaft at rest.](../../docs-assets/simulation/rotor-response.png)

*Six-second runs of the same model at a 1 ms time step. The dots mark the angles at 1 s. The first peaks come later, at 1.134 s with default drag (2.631 rad) and 1.146 s with double drag (2.373 rad).*

---

[Module contents](README.md) · [Course overview](../../README.md)
