# 4.4b · Build a two-wheel differential-drive car

A driver requests **0.20 m/s forward and 1.0 rad/s to the left**. Which wheel should turn faster? Build a car, calculate both targets and check what the wheels actually do.

![MuJoCo render of the teal two-wheel car with an orange front strip and white wheel markers](../../docs-assets/simulation/diff_drive.png)

The orange strip marks the front. Stand behind the car and look forward. The left wheel is on the positive **y** side, forward is **+x** and up is **+z**. Positive yaw turns the nose left.

## 1. Start with a chassis

Work on your exercise branch. This car uses local files and needs no model download. Keep the supplied files open as references and build your own version in a new directory.

Save the course path in `LAB`.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Go there before asking Git which branch you are on.

```console
$ cd "$LAB"
(no output)
```

```console
$ git branch --show-current
exercise/ada
```

If you see `main`, switch to your exercise branch before continuing. Prepare a folder for experiments.

```console
$ mkdir -p practice
(no output)
```

Choose a new name for this car. If you already have a `car` directory, use `car2` in the next command instead.

```console
$ CAR="$LAB/practice/car"
(no output)
```

Create the directory. If Bash reports that it exists, choose a different name above.

```console
$ mkdir "$CAR"
(no output)
```

```console
$ cd "$CAR"
(no output)
```

Check where the editor should save your work.

```console
$ pwd
/home/ada/git/robotics-training/practice/car
```

Create `diff_drive.xml` there. Start with this complete MuJoCo scene.

```xml
<mujoco model="My first car">
  <compiler angle="radian"/>
  <option timestep="0.002" integrator="implicitfast" cone="elliptic"/>
  <worldbody>
    <geom type="plane" size="0 0 .05"/>
    <body name="base_link" pos="0 0 .051">
      <freejoint/>
      <geom name="chassis" type="box" size=".14 .09 .025"
            mass="1.0" rgba=".06 .63 .61 1"/>
    </body>
  </worldbody>
</mujoco>
```

A MuJoCo box uses **half lengths**. The chassis is 0.28 m long, 0.18 m wide and 0.05 m high. Its free joint lets it fall, roll and turn. Predict the height of its centre after it settles on the floor without wheels.

Run this check from your new directory after each edit. It uses the virtual environment from [Lesson 1.3](../01-environment/03-build-tools-and-python.md) without activating it in the ROS shell.

[car_trials.py](../../tools/car_trials.py) reads `diff_drive.xml` from your **current directory**. Its `dimensions` check lets the model settle, then counts the position coordinates (`q`), velocity coordinates (`v`) and motor inputs.

```console
$ "$LAB/.venv/bin/python" "$LAB/tools/car_trials.py" dimensions
q, v, motors 7 6 0
height in metres 0.0249
```

Expect `7 6 0` and a height near 0.025 m. Identify the three position coordinates and the four quaternion components. Why does the same floating body need only six velocity coordinates?

## 2. Add wheels and floor contacts

Open the [reference MJCF](../../robots/mrs_models/diff_drive.xml). Bring its entire `<default>` block into your file, just before `<worldbody>`. Read the `wheel` and `skid` classes. The wheel cylinder has radius 0.05 m and half-width 0.015 m. Its rotation aligns the cylinder with the axle.

Add these elements **inside** `base_link`, after the chassis geometry.

```xml
<geom class="skid" pos=".115 0 -.038"/>
<geom class="skid" pos="-.115 0 -.038"/>
<body name="left_wheel" pos="0 .12 0">
  <joint name="left_wheel_joint" type="hinge" axis="0 1 0"/>
  <geom class="wheel"/>
</body>
```

1. Duplicate the wheel body for the right side. Change both names and set its position to `0 -.12 0`. Keep the same joint axis. Positive wheel speeds should move both sides forward.
2. Check the geometry. Each skid reaches 0.038 + 0.012 = 0.050 m below the chassis centre. These low-friction supports limit pitching while the two powered wheels steer.
3. Run the check again. Each wheel joint adds one angle and one velocity.

```console
$ "$LAB/.venv/bin/python" "$LAB/tools/car_trials.py" dimensions
q, v, motors 9 8 0
height in metres 0.0499
```

Add the orange front strip and both white wheel markers from the reference. The strip has mass. The markers rotate with the wheels and have no mass or collision response. For the same appearance as the render, also copy the lighting, visual, asset and floor definitions, replacing your original plane.

Now add two velocity servos **after** `</worldbody>`, before `</mujoco>`.

```xml
<actuator>
  <velocity name="left_drive" joint="left_wheel_joint"
            kv=".35" ctrlrange="-12 12" forcerange="-1.2 1.2"/>
  <velocity name="right_drive" joint="right_wheel_joint"
            kv=".35" ctrlrange="-12 12" forcerange="-1.2 1.2"/>
</actuator>
```

Check that MuJoCo found both actuators.

```console
$ "$LAB/.venv/bin/python" "$LAB/tools/car_trials.py" dimensions
q, v, motors 9 8 2
height in metres 0.0499
``` The targets are wheel speeds in rad/s. Each servo can apply up to 1.2 N·m in either direction. A target and a measured speed can differ.

## 3. Describe the same car for ROS

Create `diff_drive.urdf`. Start with this base and left wheel. Add a right link and joint by mirroring the lateral offset. Match the remaining visual elements against the [reference URDF](../../robots/mrs_models/diff_drive.urdf).

```xml
<robot name="diff_drive">
  <link name="base_link">
    <visual><geometry><box size=".28 .18 .05"/></geometry></visual>
  </link>
  <link name="left_wheel">
    <visual>
      <origin rpy="1.570796 0 0"/>
      <geometry><cylinder radius=".05" length=".03"/></geometry>
    </visual>
  </link>
  <joint name="left_wheel_joint" type="continuous">
    <parent link="base_link"/><child link="left_wheel"/>
    <origin xyz="0 .12 0"/><axis xyz="0 1 0"/>
  </joint>
</robot>
```

URDF uses full lengths here. The simulator publishes the moving transform from `world` to `base_link`. The ROS robot state publisher combines the URDF with measured joint angles to locate each wheel.

Create `diff_drive.yaml`. Measure the distance **between the wheel centres** before filling in `track`. The chassis width would give the wrong turn rate.

```yaml
mode: velocity
joints: [left_wheel_joint, right_wheel_joint]
actuator_names: [left_drive, right_drive]
lower: [-12.0, -12.0]
upper: [12.0, 12.0]
wheel_radius: 0.05
track: 0.24
```

Compare with the [reference YAML](../../robots/mrs_models/diff_drive.yaml). The [launch file](../../robots/mrs_sim/robot.launch.py) reads this table and passes selected parameters to each node. Trace `left_wheel_joint` across all three files. Which file connects it to a physical actuator? Which one describes how to draw it?

## 4. Predict the motion before launching ROS

Let `v` be forward speed in m/s, `w` yaw rate in rad/s, `b` track and `r` radius. During a left turn, the right wheel travels farther.

```text
left  = (v - w * b / 2) / r
right = (v + w * b / 2) / r
```

For the opening request, the two ground speeds are 0.08 and 0.32 m/s. Divide each by 0.05 m to get **1.6 and 6.4 rad/s**. With ideal rolling, the centre follows a circle of radius 0.20 m.

Check the mechanics with four fixed inputs, each from a fresh reset. This bench test sets the two motor targets once. The live ROS exercise uses a separate controller process.

```console
$ "$LAB/.venv/bin/python" "$LAB/tools/car_trials.py" trials
(0, 0) x=0.000 y=-0.000 yaw=0.000 wheels=(-0.000, -0.000)
(4, 4) x=0.389 y=-0.000 yaw=-0.000 wheels=(3.944, 3.944)
(-2.4, 2.4) x=0.000 y=0.000 yaw=1.818 wheels=(-2.281, 2.290)
(1.6, 6.4) x=0.206 y=0.266 yaw=1.847 wheels=(1.688, 6.254)
```

The first pair in each line is the input. `wheels` gives the measured speeds in rad/s. A displayed `-0.000` is a tiny negative number rounded to three decimal places.

These are measured results from the supplied MJCF in MuJoCo 3.3.7, after 1,000 steps of 0.002 s. Each trial lasts exactly two simulated seconds.

| Left, right (rad/s) | Ideal prediction | Measured x, y (m) | Measured yaw (rad) |
|---|---|---|---|
| 0, 0 | Stay still | 0.000, 0.000 | 0.000 |
| 4, 4 | Advance 0.400 m | 0.389, 0.000 | 0.000 |
| −2.4, 2.4 | Spin left 2.000 rad | 0.000, 0.000 | 1.818 |
| 1.6, 6.4 | Turn left through 2.000 rad | 0.206, 0.266 | 1.847 |

In the straight trial, the measured final wheel speeds were about 3.944 rad/s. Inspect the servo gain, damping and floor contacts. Explain why assuming instantaneous, perfect rolling overestimates travel.

## 5. Launch your model with an external controller

Compare the three files before installing your version. Run these commands from the same practice directory. A difference from `diff` is a prompt to review the change.

```console
$ MODEL_DIR="$LAB/robots/mrs_models"
(no output)
```

The following example keeps the student's title for the model. `<` marks the line from the supplied file, `>` the one from the student's file. You may have more differences. Identical files give no output.

```console
$ diff "$MODEL_DIR/diff_drive.xml" diff_drive.xml
1c1
< <mujoco model="MRS differential drive">
---
> <mujoco model="My first car">
```

Now compare the URDF geometry.

```console
$ diff "$MODEL_DIR/diff_drive.urdf" diff_drive.urdf
(no output)
```

Check the YAML separately.

```console
$ diff "$MODEL_DIR/diff_drive.yaml" diff_drive.yaml
(no output)
```

Return to the repository root.

```console
$ cd "$LAB"
(no output)
```

Confirm that the package holds no unsaved Git changes.

```console
$ git status --short -- robots/mrs_models
(no output)
```

On your exercise branch, save any existing model edits in a commit first. To run your version, copy just your three files into the package. To run the supplied baseline, skip the copy.

The `-i` option asks before replacing each file. At each prompt, type `y` and press Enter only if you have reviewed that file. A reply of `n` keeps the existing copy.

```console
$ cp -i "$CAR/diff_drive.xml" "$MODEL_DIR/"
cp: overwrite '/home/ada/git/robotics-training/robots/mrs_models/diff_drive.xml'? y
```

```console
$ cp -i "$CAR/diff_drive.urdf" "$MODEL_DIR/"
cp: overwrite '/home/ada/git/robotics-training/robots/mrs_models/diff_drive.urdf'? y
```

```console
$ cp -i "$CAR/diff_drive.yaml" "$MODEL_DIR/"
cp: overwrite '/home/ada/git/robotics-training/robots/mrs_models/diff_drive.yaml'? y
```

Check the changes. Press `q` if Git opens a pager. If all three files matched, the command is silent.

```console
$ git diff -- robots/mrs_models
…
-<mujoco model="MRS differential drive">
+<mujoco model="My first car">
…
```

Build in a fresh Bash terminal with the Python virtual environment deactivated.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

Load Jazzy.

```console
$ source /opt/ros/jazzy/setup.bash
(no output)
```

Link and build the five packages. The exact time depends on your computer.

```console
$ bash "$LAB/tools/build_robots.sh"
…
Summary: 5 packages finished [8.2s]
Source this in every ROS terminal after the Jazzy underlay: /home/ada/ros_ws/install/local_setup.bash
```

Open three new terminals. Run the following setup in **each** of A, B and C. Keep hardware drivers disconnected and use the same simulation-only ROS domain in all terminals.

```console
$ export LAB="$HOME/git/robotics-training"
(no output)
```

```console
$ source /opt/ros/jazzy/setup.bash
(no output)
```

Load the packages you built.

```console
$ source ~/ros_ws/install/local_setup.bash
(no output)
```

Use the same domain number in A, B and C.

```console
$ export ROS_DOMAIN_ID=46
(no output)
```

Restrict discovery to this computer.

```console
$ export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
(no output)
```

**Terminal A** starts the system. Append `viewer:=true rviz:=true` for both windows on a graphical desktop.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=diff_drive controller:=true
…
[INFO] [simulator-1]: process started with pid [23]
[INFO] [controller-2]: process started with pid [25]
[INFO] [robot_state_publisher-3]: process started with pid [29]
…
```

**Terminal B** runs a short [motion check](../../tools/check_robot.py). It requests 0.2 m/s, waits for two positive wheel commands and more than 3 cm of travel, then verifies zero wheel targets. Check that no other driver is publishing velocity requests.

```console
$ python3 "$LAB/tools/check_robot.py" diff_drive
/diff_drive moved 0.0327 m
PASS · wheel commands stopped
```

Now identify who owns the wheel command. Look for one publisher, `controller`, and one subscriber, `simulator`.

```console
$ ros2 topic info -v /diff_drive/command
Type: sensor_msgs/msg/JointState
Publisher count: 1
Node name: controller
Node namespace: /diff_drive
…
Subscription count: 1
Node name: simulator
Node namespace: /diff_drive
…
```

**Terminal B** can now request a left arc at 10 Hz. The publisher exits after 100 messages. Use **Terminal C** to observe while the request is active. Repeat the publish command if you need more time to inspect each topic.

```console
$ ros2 topic pub --rate 10 --times 100 /diff_drive/cmd_vel geometry_msgs/msg/Twist '{linear: {x: 0.20}, angular: {z: 1.0}}'
publisher: beginning loop
publishing #1: geometry_msgs.msg.Twist(linear=geometry_msgs.msg.Vector3(x=0.2, y=0.0, z=0.0), angular=geometry_msgs.msg.Vector3(x=0.0, y=0.0, z=1.0))
…
```

First inspect the two target velocities in **C**. Long messages below show selected lines. The final digits can vary.

```console
$ ros2 topic echo /diff_drive/command --once
…
name:
- left_wheel_joint
- right_wheel_joint
position: []
velocity:
- 1.6000000000000003
- 6.3999999999999995
effort: []
---
```

Compare with the measured velocities in the same joint order.

```console
$ ros2 topic echo /diff_drive/joint_states --once
…
velocity:
- 1.6431948058015928
- 6.196808569774137
effort:
- -0.01511818203055737
- 0.07111700057905201
---
```

Where is the car now? Your position will depend on when you sample it.

```console
$ ros2 topic echo /diff_drive/base_pose --once
…
  frame_id: world
pose:
  position:
    x: -0.053856808402625175
    y: 0.023823116061050337
    z: 0.0500021769982784
…
```

Has the simulator received a recent command?

```console
$ ros2 topic echo /diff_drive/command_fresh --once
data: true
---
```

In [ControllerFrame](../../robots/mrs_control/controller.cpp), find the Twist callback. A mutex protects the request while a second thread takes a copy every 5 ms. [DifferentialDrive::advance](../../robots/mrs_control/policy.hpp) converts that copy into two wheel targets. In the [simulator](../../robots/mrs_sim/sim.cpp), find the thread that advances the physics every 2 ms. Which process could stay unchanged if you replaced the simulator with a motor driver that spoke the same ROS interface?

| Topic under `/diff_drive` | Type | What to inspect |
|---|---|---|
| `cmd_vel` | `geometry_msgs/msg/Twist` | The driver requests forward speed and yaw rate. |
| `command` | `sensor_msgs/msg/JointState` | The external controller writes named wheel targets in `velocity`. Expect 1.6 and 6.4 rad/s during the arc. |
| `joint_states` | `sensor_msgs/msg/JointState` | The simulator reports actual angles, velocities and actuator efforts. |
| `base_pose` | `geometry_msgs/msg/PoseStamped` | The simulated pose is expressed in `world`. |
| `command_fresh` | `std_msgs/msg/Bool` | The simulator reports whether a valid wheel command arrived within 250 ms. |

**Why can a stopped car report `true`?** Repeat the first and last echo after the driver exits. While state feedback is arriving, the controller sends zero wheel speeds after 300 ms without a new `cmd_vel`. Those zeros count as fresh commands. If joint feedback is 100 ms old, the controller suspends publication. If valid wheel commands themselves stop for 250 ms, the simulator sets its velocity targets to zero and reports `false`. To see the second state, stop the launch and restart with `controller:=false`. Explain which timeout belongs to which process. Restart with `controller:=true` before the next test.

## 6. Change one dimension

Widen the track to **0.30 m**. Move both wheel centres to y = ±0.15 m in the package MJCF and URDF. Leave the YAML unchanged for one run. Rebuild and restart after each change. For a pure turn, request zero forward motion and a yaw rate of 1 rad/s in B.

```console
$ ros2 topic pub --rate 10 --times 100 /diff_drive/cmd_vel geometry_msgs/msg/Twist '{angular: {z: 1.0}}'
publisher: beginning loop
publishing #1: geometry_msgs.msg.Twist(linear=geometry_msgs.msg.Vector3(x=0.0, y=0.0, z=0.0), angular=geometry_msgs.msg.Vector3(x=0.0, y=0.0, z=1.0))
…
```

Repeat the command and pose checks in C.

- With the old YAML, expect −2.4 and +2.4 rad/s. The ideal yaw rate with the wider track drops to 0.8 rad/s.
- Update `track` in YAML to 0.30. Predict the new wheel commands, then check for −3.0 and +3.0 rad/s. Use the measured pose to assess the turn.

Check the turn with the two-second bench test in the package model directory. The path matters because the wider model now lives in the package.

```console
$ cd "$LAB/robots/mrs_models"
(no output)
```

The `wide` check applies the old and new wheel targets to that same model.

```console
$ "$LAB/.venv/bin/python" "$LAB/tools/car_trials.py" wide
(-2.4, 2.4) x=-0.000 y=-0.000 yaw=1.490 wheels=(-2.289, 2.290)
(-3.0, 3.0) x=-0.000 y=-0.000 yaw=1.882 wheels=(-2.882, 2.866)
```

Using the supplied car with the wider track, we measured 1.490 and 1.882 rad respectively.

Show where the wheel spacing enters the calculation. Explain why changing the URDF alone changes the view in RViz while leaving the simulated path unchanged.

## Optional · Add a downward rangefinder

Attach a small ground probe 5 cm forward of the axle, just below the chassis. Add this site inside `base_link` in the MJCF. The quaternion rotates the site's positive z-axis downward.

```xml
<site name="ground_probe" pos=".05 0 -.026" quat="0 1 0 0" size=".002"/>
```

Add the sensor directly under `<mujoco>`, alongside the actuator block.

```xml
<sensor>
  <rangefinder name="clearance" site="ground_probe"/>
</sensor>
```

In the URDF, add the same frame inside `<robot>`.

```xml
<link name="ground_probe"/>
<joint name="ground_probe_fixed" type="fixed">
  <parent link="base_link"/><child link="ground_probe"/>
  <origin xyz=".05 0 -.026" rpy="3.14159265359 0 0"/>
</joint>
```

Check the initial reading before stepping physics.

```console
$ cd "$LAB/robots/mrs_models"
(no output)
```

Use the `clearance` check. This time the script calculates the sensor reading at reset, before the car settles.

```console
$ "$LAB/.venv/bin/python" "$LAB/tools/car_trials.py" clearance
clearance in metres 0.0250
```

Expect **0.025 m** from 0.051 − 0.026. Rebuild and relaunch. In a prepared ROS terminal, verify the mounting offset. Give the frames a moment to appear, then stop with Ctrl+C.

```console
$ ros2 run tf2_ros tf2_echo base_link ground_probe
…
- Translation: [0.050, 0.000, -0.026]
…
```

That transform stays fixed as the measured distance to the floor changes.

MuJoCo now computes the reading. A ROS sensor topic still needs an explicit publisher. As an extension, find the sample copied by [Plant::read](../../robots/mrs_sim/plant.hpp), add the sensor measurement there and publish it from the simulator. Keep the decision to stop or steer in the external controller.

**Show your work.** From a fresh terminal, demonstrate a straight run and a turn. Locate the motor limits, the wheel conversion and the two command timeouts. Predict the effect of one new track width before touching the files.

## References

- [MuJoCo 3.3.7 XML reference](https://mujoco.readthedocs.io/en/3.3.7/XMLreference.html) · Look up `geom`, `velocity` and `rangefinder` to check sizes, control limits and ray direction.
- [ROS 2 Jazzy topic publisher](https://github.com/ros2/ros2cli/blob/jazzy/ros2topic/ros2topic/verb/pub.py) · Find how `--rate` and `--times` affect the command stream.

---

[Module contents](README.md) · [Course overview](../../README.md)
