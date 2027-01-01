# 4.3 · Trace a command through the external controller

![Franka Research 3 in MuJoCo at the start of the tracking experiment](../../docs-assets/simulation/fr3.png)

*Watch the wrist as the base rotates. Your task is to follow one angle through three distinct signals, the target, the motor reference and the measured angle.*

Follow the [run-terminal setup](02-reference-simulation.md) in **A** and **B**. If a robot from the previous lesson is still running, stop it with **Ctrl+C** in its launch terminal.

**Terminal A.** Start the FR3 with a separate controller. Look for three process names. The numbers in brackets are assigned at startup. Keep A running. Omit `viewer:=true` on a headless computer.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=true viewer:=true
…
[INFO] [simulator-1]: process started with pid [319]
[INFO] [controller-2]: process started with pid [321]
[INFO] [robot_state_publisher-3]: process started with pid [323]
…
```

**Terminal B.** Check who is sending motor commands. Wait for the model to load and ROS to discover both ends of the connection. If the subscription count is still zero at startup, wait a few seconds and repeat.

```console
$ ros2 topic info /fr3/command --verbose
Type: sensor_msgs/msg/JointState
…
Publisher count: 1
…
Node name: controller
Node namespace: /fr3
…
Subscription count: 1
…
Node name: simulator
…
```

There should be exactly one publisher of motor commands. If you see more, stop and find the extra publisher before sending a target. Next, inspect the controller's subscriptions. Which two inputs does it combine?

```console
$ ros2 node info /fr3/controller
/fr3/controller
  Subscribers:
    /fr3/joint_states: sensor_msgs/msg/JointState
    /fr3/target: sensor_msgs/msg/JointState
    …
  Publishers:
    /fr3/command: sensor_msgs/msg/JointState
    …
```

Read the measured position of joint 1 before commanding it. The first value below is very close to zero.

```console
$ ros2 topic echo /fr3/joint_states --once
…
name:
- fr3_joint1
- fr3_joint2
…
position:
- -5.160470237592437e-10
- 0.0058140682315071775
…
```

Predict how many seconds a 0.15 rad change takes at a reference speed of 0.30 rad/s. Ask the controller for this joint angle once. Keep the entire quoted message on one line.

```console
$ ros2 topic pub --once /fr3/target sensor_msgs/msg/JointState "{name: [fr3_joint1], position: [0.15]}"
publisher: beginning loop
publishing #1: sensor_msgs.msg.JointState(…, name=['fr3_joint1'], position=[0.15], velocity=[], effort=[])
```

Once the ramp finishes, sample the **motor command**. A target for one joint has produced references for all seven.

```console
$ ros2 topic echo /fr3/command --once
…
name:
- fr3_joint1
- fr3_joint2
- fr3_joint3
- fr3_joint4
- fr3_joint5
- fr3_joint6
- fr3_joint7
position:
- 0.15
- 0.0
- 0.0
- -1.57079
- 0.0
- 1.57079
- -0.7853
velocity: []
effort: []
---
```

Read the **measured angle** again. At steady state you should see a value near 0.15 rad. Why might the joint reach this value later than the reference?

```console
$ ros2 topic echo /fr3/joint_states --once
…
name:
- fr3_joint1
…
position:
- 0.14999846584503834
…
```

## Locate four operations

| Operation | Where to look | What to verify |
|---|---|---|
| Receive a measurement | [ControllerFrame::receive](../../robots/mrs_control/controller.cpp) | A complete sample is reordered by joint name. A sparse target changes only the specified joints. |
| Run the worker | [ControllerFrame::run and advance](../../robots/mrs_control/controller.cpp) | The ROS executor handles callbacks. The worker copies a consistent snapshot under a mutex, releases the lock and computes the command. |
| Calculate a reference | [Posture::advance](../../robots/mrs_control/policy.hpp) | Limit each increment to speed times elapsed time. If the reference is already 0.20 rad ahead of a measured joint, block steps that increase the lag. |
| Apply the reference | [Simulator::accept](../../robots/mrs_sim/sim.cpp) and [Plant::step](../../robots/mrs_sim/plant.hpp) | Reject malformed packets. Write the named setpoints to the native actuators and advance physics. |

The reference generator is a small example of the lab's external control structure. The model already contains a low-level position servo. Measured lag limits how far the reference can advance. This exercise provides no gravity compensation or task-space controller.

## Test the control law in isolation

In **B**, work from the course root. This test compiles the control law directly and can run independently of the ROS nodes in A.

Create the folder for the test executable. If it exists, `-p` leaves it in place.

```console
$ mkdir -p runs
(no output)
```

Compile the C++17 test. The `-o` option selects the destination.

```console
$ g++ -std=c++17 -Wall -Wextra robots/mrs_control/check_policy.cpp -o runs/check_policy
(no output)
```

Run the executable and check the final line.

```console
$ ./runs/check_policy
PASS · wheel conversion, saturation, slew rate and tracking guard
```

Read [the four numerical cases](../../robots/mrs_control/check_policy.cpp). Find the largest reference increment in a nominal 5 ms step. Change the measured angle in the lag test to a value just inside the threshold and predict the failing assertion. Recompile before rerunning the test, then restore the original test and compile it again.

## Change robots without changing the worker

![UR5e with six driven joints rendered at its MuJoCo home pose](../../docs-assets/simulation/ur5e.png)

**Terminal A.** Stop the FR3 launch with **Ctrl+C**. Wait for the prompt, then start the UR5e. Keep this launch running.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=ur5e controller:=true viewer:=true
…
[INFO] [simulator-1]: process started with pid [567]
[INFO] [controller-2]: process started with pid [569]
[INFO] [robot_state_publisher-3]: process started with pid [571]
…
```

**Terminal B.** Request a change in the shoulder angle. Pay attention to the new namespace and joint name.

```console
$ ros2 topic pub --once /ur5e/target sensor_msgs/msg/JointState "{name: [shoulder_pan_joint], position: [-1.45]}"
publisher: beginning loop
publishing #1: sensor_msgs.msg.JointState(…, name=['shoulder_pan_joint'], position=[-1.45], velocity=[], effort=[])
```

Check which measured angle is closest to the requested value.

```console
$ ros2 topic echo /ur5e/joint_states --once
…
name:
- shoulder_pan_joint
- shoulder_lift_joint
- elbow_joint
…
position:
- -1.4500000269532674
- -1.5627206108081555
- 1.5787262229279069
…
```

Now check the resulting position of the tool attachment in the base frame. The translation is measured in metres. Wait for the first transform to appear. This command continues printing until you stop it.

```console
$ ros2 run tf2_ros tf2_echo base_link attachment_site
…
- Translation: [-0.192, 0.474, 0.480]
- Rotation: in Quaternion (xyzw) [0.998, 0.060, 0.001, 0.009]
…
```

Stop tf2 in B with **Ctrl+C**. Leave A running for the failure exercise. In [ur5e.yaml](../../robots/mrs_models/ur5e.yaml), trace `shoulder_pan_joint` to `shoulder_pan`. Find both names in the model XML. Explain why using actuator names as ROS joint names would break the UR5e even if it happened to work for the FR3.

**Failure exercise.** Send `elbow_joint` a target of 4.0 rad in this simulation. The controller should reject it. Confirm the previous command remains intact. Explain where this check belongs when the input originates in another ROS process. Stop the launch in A with **Ctrl+C** before the next lesson.

---

[Module contents](README.md) · [Course overview](../../README.md)
