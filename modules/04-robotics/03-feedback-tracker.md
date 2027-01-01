# 4.3 · Trace a command through the external controller

Start with the [run-terminal setup](02-reference-simulation.md). Launch the FR3 with a separate controller in A. In B verify that the simulator has exactly one command publisher.

```bash
# A
ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=true
```

```bash
# B
ros2 topic info /fr3/command --verbose
ros2 node info /fr3/controller
ros2 topic echo /fr3/joint_states --once
ros2 topic pub --once /fr3/target sensor_msgs/msg/JointState \
  "{name: [fr3_joint1], position: [0.15]}"
ros2 topic echo /fr3/command --once
```

The target asks one joint to move. The command carries **all seven** motor references. The measured angle comes from a third topic. Predict how many seconds a 0.15 rad change takes at a reference speed of 0.30 rad/s. Why could the measured joint arrive later?

## Locate four operations

| Operation | Where to look | What to verify |
|---|---|---|
| Receive a measurement | [ControllerFrame::receive](../../robots/mrs_control/controller.cpp) | A complete sample is reordered by joint name. A sparse target changes only the specified joints. |
| Run the worker | [ControllerFrame::run and advance](../../robots/mrs_control/controller.cpp) | The ROS executor handles callbacks. The worker copies a consistent snapshot under a mutex, releases the lock and computes the command. |
| Calculate a reference | [Posture::advance](../../robots/mrs_control/policy.hpp) | Limit each increment to speed times elapsed time. If the reference is already 0.20 rad ahead of a measured joint, block steps that increase the lag. |
| Apply the reference | [Simulator::accept](../../robots/mrs_sim/sim.cpp) and [Plant::step](../../robots/mrs_sim/plant.hpp) | Reject malformed packets. Write the named setpoints to the native actuators and advance physics. |

The reference generator is a small example of the lab's external control structure. The model already contains a low-level position servo. Measured lag limits how far the reference can advance. This exercise provides no gravity compensation or task-space controller.

## Test the control law in isolation

```bash
cd "$LAB"
mkdir -p runs
g++ -std=c++17 -Wall -Wextra robots/mrs_control/check_policy.cpp -o runs/check_policy
./runs/check_policy
```

Read [the four numerical cases](../../robots/mrs_control/check_policy.cpp). Find the largest reference increment in a nominal 5 ms step. Change the measured angle in the lag test to a value just inside the threshold and predict the failing assertion. Restore the test after your experiment.

## Change robots without changing the worker

![UR5e with six driven joints rendered at its MuJoCo home pose](../../docs-assets/simulation/ur5e.png)

Stop the FR3 launch. In A start `ros2 launch mrs_sim robot.launch.py robot:=ur5e controller:=true`. In B run the following.

```bash
ros2 topic pub --once /ur5e/target sensor_msgs/msg/JointState \
  "{name: [shoulder_pan_joint], position: [-1.45]}"
ros2 topic echo /ur5e/joint_states --once
ros2 run tf2_ros tf2_echo base_link attachment_site
```

Stop tf2 with Ctrl+C. In [ur5e.yaml](../../robots/mrs_models/ur5e.yaml), trace `shoulder_pan_joint` to `shoulder_pan`. Find both names in the model XML. Explain why using actuator names as ROS joint names would break the UR5e even if it happened to work for the FR3.

**Failure exercise.** Send `elbow_joint` a target of 4.0 rad in this simulation. The controller should reject it. Confirm the previous command remains intact. Explain where this check belongs when the input originates in another ROS process.

---

[Module contents](README.md) · [Course overview](../../README.md)
