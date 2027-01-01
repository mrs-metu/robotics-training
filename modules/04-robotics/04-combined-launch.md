# 4.4 · Configure the launch and inspect Go1

![Unitree Go1 standing on all four feet in the MuJoCo home pose](../../docs-assets/simulation/go1.png)

Go1 has 12 driven joints and a free trunk. Your task is a small posture change while observing the trunk and foot frames. This is a standing experiment. It does not include a gait generator.

## Read the launch file before starting it

Follow [robot.launch.py](../../robots/mrs_sim/robot.launch.py) from `generate_launch_description` to `configure`. Use the [run-terminal setup](02-reference-simulation.md) in **A**, **B** and **C**.

**Terminal A.** List the available options first. The `--show-args` option prints the choices and exits without launching a robot.

```console
$ ros2 launch mrs_sim robot.launch.py --show-args
Arguments (pass arguments as '<name>:=<value>'):
    'robot':
        One of: ['fr3', 'ur5e', 'go1', 'diff_drive']
        (default: 'diff_drive')
    …
    'controller':
        no description given
        (default: 'false')
    …
    'rviz':
        no description given
        (default: 'false')
```

Start Go1 with the controller and RViz. Omit `rviz:=true` for headless use. Add `viewer:=true` to see the physical scene as well. Leave A running while you work in B and C.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=go1 controller:=true rviz:=true
…
[INFO] [simulator-1]: process started with pid [223]
[INFO] [controller-2]: process started with pid [225]
[INFO] [robot_state_publisher-3]: process started with pid [227]
[INFO] [rviz2-4]: process started with pid [229]
…
```

The launch loads [go1.yaml](../../robots/mrs_models/go1.yaml), resolves the cached scene, passes different parameter subsets to two executables and loads [go1.urdf](../../robots/mrs_models/go1.urdf) into the state publisher. This YAML is an input to the launch script. The [ROS parameter file in Lesson 3.5](../03-ros2/05-parameters-and-launch.md) instead uses the `ros__parameters` structure.

**Terminal B.** Read the active reference speed from the controller. Compare it with the YAML file. Its unit is rad/s.

```console
$ ros2 param get /go1/controller speed
Double value is: 0.3
```

Read the actuator names from the simulator. Look for four groups of three. The first group belongs to the front-right leg.

```console
$ ros2 param get /go1/simulator actuator_names
String values are: ['FR_hip', 'FR_thigh', 'FR_calf', 'FL_hip', 'FL_thigh', 'FL_calf', 'RR_hip', 'RR_thigh', 'RR_calf', 'RL_hip', 'RL_thigh', 'RL_calf']
```

Check which physical scene the simulator loaded. The home directory will depend on your username.

```console
$ ros2 param get /go1/simulator scene
String value is: /home/ada/.cache/mrs_models/go1/scene.xml
```

Measure the pose of the trunk in the world. In this example the trunk origin is approximately 0.264 m above the floor. Small differences as the robot settles are normal.

```console
$ ros2 topic echo /go1/base_pose --once
…
  frame_id: world
pose:
  position:
    x: -0.01020958980382054
    y: 0.00015424057663618153
    z: 0.26443731031685724
…
```

Now measure the front-right foot in the trunk frame. A negative z value here means the foot lies below the trunk. **Keep this command running in B** so you can see the effect of the change in C.

```console
$ ros2 run tf2_ros tf2_echo trunk FR
…
- Translation: [0.196, -0.130, -0.255]
- Rotation: in Quaternion (xyzw) [-0.006, -0.460, 0.003, 0.888]
…
```

In RViz select `world` as the fixed frame. If no model appears, inspect `/go1/robot_description` and the RobotModel description topic. Switch to `trunk`. Which apparent motion disappears? Explain why a floating base contributes seven position coordinates and six velocity coordinates while requiring zero motor commands.

![Go1 in RViz with the world grid and four foot markers](../../docs-assets/simulation/rviz-go1.png)

*RViz screenshot from the same ROS 2 launch. Each orange marker represents a foot site. Compare [all four robots in RViz and MuJoCo](../../robots/mrs_models/README.md).*

## Trace one front leg

**Terminal C.** Request a small hip angle. Look for a change in the foot translation printed in B. A brief wait for a matching subscription is normal as the command publisher discovers the controller.

```console
$ ros2 topic pub --once /go1/target sensor_msgs/msg/JointState "{name: [FR_hip_joint], position: [0.05]}"
publisher: beginning loop
publishing #1: sensor_msgs.msg.JointState(…, name=['FR_hip_joint'], position=[0.05], velocity=[], effort=[])
```

Check the measured joint position. The foot is in contact with the floor. The measured angle can differ from the requested 0.05 rad. Record your reading and compare it with the change in the foot translation.

```console
$ ros2 topic echo /go1/joint_states --once
…
name:
- FR_hip_joint
- FR_thigh_joint
- FR_calf_joint
…
position:
- 0.013347045104067257
- 0.8915039183217474
- -1.8546861105140509
…
```

Restore the nominal hip reference and watch B again.

```console
$ ros2 topic pub --once /go1/target sensor_msgs/msg/JointState "{name: [FR_hip_joint], position: [0.0]}"
publisher: beginning loop
publishing #1: sensor_msgs.msg.JointState(…, name=['FR_hip_joint'], position=[0.0], velocity=[], effort=[])
```

Locate the actuator transmission and position and velocity addresses in [plant.hpp](../../robots/mrs_sim/plant.hpp). A motor index of zero refers to the first driven joint. The first element of `qpos` instead describes the floating base. Predict which signal a naive index-based implementation would report.

## Repeat a movement test on each robot

Stop tf2 in B with **Ctrl+C**, then stop the launch in A the same way. Repeat the pair of commands below for `go1`, `ur5e`, `fr3` and `diff_drive`, one robot at a time. Change the ID in **both** terminals.

**Terminal A.** Launch one robot without the graphical windows. Leave it running until the test in B finishes.

```console
$ ros2 launch mrs_sim robot.launch.py robot:=go1 controller:=true
…
[INFO] [simulator-1]: process started with pid [701]
[INFO] [controller-2]: process started with pid [703]
[INFO] [robot_state_publisher-3]: process started with pid [705]
…
```

**Terminal B.** Run the movement check. The reported distance or angle will vary with timing. When the prompt returns, stop A before switching robots.

```console
$ python3 "$LAB/tools/check_robot.py" go1
/go1 moved 0.0220 rad at FR_hip_joint
PASS · original reference restored
```

Read [check_robot.py](../../tools/check_robot.py). It sends a small request, checks both the intermediate command and a measured displacement, then restores the reference or stops the wheels. A printed PASS confirms that specific movement. It says nothing about walking stability, collision avoidance or physical hardware readiness.

**Make a launch of your own.** Read the [short FR3 launch](../../examples/robotics/bench.launch.py). After stopping all other robots, start this launch in A. It starts the FR3 and its controller without typing the two options yourself.

```console
$ ros2 launch "$LAB/examples/robotics/bench.launch.py"
…
[INFO] [simulator-1]: process started with pid [275]
[INFO] [controller-2]: process started with pid [277]
[INFO] [robot_state_publisher-3]: process started with pid [279]
…
```

Stop A with **Ctrl+C**. Copy the file to your practice directory and adapt it to start the UR5e with a viewer. Show which argument disables the external controller while leaving the physical model intact.

---

[Module contents](README.md) · [Course overview](../../README.md)
