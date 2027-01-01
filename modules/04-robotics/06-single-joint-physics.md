# 4.6 · Test the physics of one joint

Open a fresh Ubuntu terminal for this standalone Python experiment. It runs in the virtual environment from Module 1 and needs no ROS nodes. Open [magnet.py](../../examples/robotics/magnet.py) and locate the hinge, its angular encoder and the applied torque.

## Predict the first step

A dipole rotates with a shaft about +z. At rest the dipole points along +x and the field points along +y. Gravity is disabled. The shaft inertia is 0.0001 kg·m², the dipole moment is 0.1 A·m² and the field is 0.01 T. The field angle is measured from +x.

$$
\tau_z = mB\sin(\phi-q)-c\dot q|\dot q|,
\qquad \ddot q = \tau_z/I.
$$

At zero angle and speed, the torque is +0.001 N·m. The initial acceleration should be +10 rad/s². Check the sign by applying the right-hand rule to the magnetic moment and field.

## Run three experiments

First point `LAB` at your course folder. You can use the same terminal for the entire experiment.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Activate the course Python environment. The prompt may gain a `(.venv)` prefix.

```console
$ source "$LAB/.venv/bin/activate"
(no output)
```

**Run 1.** Use the default field and drag. Compare the first number with your predicted angular acceleration in rad/s². The script runs to completion, prints three lines and returns to the prompt. Your final digits may differ.

```console
$ python "$LAB/examples/robotics/magnet.py"
initial acceleration 10.0
encoder [rad] 2.552729760127693
peak absolute angle over 1 s [rad] 2.552729760127693
```

**Run 2.** Switch off the field. With zero initial speed, what torque could start the motion?

```console
$ python "$LAB/examples/robotics/magnet.py" --field 0
initial acceleration 0.0
encoder [rad] 0.0
peak absolute angle over 1 s [rad] 0.0
```

**Run 3.** Start again with the default field and double the drag coefficient. Look for the value that stays the same as Run 1 and the values that change.

```console
$ python "$LAB/examples/robotics/magnet.py" --drag 0.00004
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

**Extend the experiment.** Increase the duration to observe several oscillations. Record time and angle under `$LAB/runs/` and compare successive peaks relative to the field direction. Explain why the drag term must reverse sign when angular velocity changes sign. These parameters describe a simplified model. Calibration against a physical rotor would require measurements.

![Shaft angle over six seconds. Doubling drag reduces overshoot, and turning the field off leaves the shaft at rest.](../../docs-assets/simulation/rotor-response.png)

*Six-second runs of the same model at a 1 ms time step. The dots mark the angles at 1 s. The first peaks come later, at 1.134 s with default drag (2.631 rad) and 1.146 s with double drag (2.373 rad).*

---

[Module contents](README.md) · [Course overview](../../README.md)
