# 4.4 · Configure the launch and inspect Go1

![Unitree Go1 standing on all four feet in the MuJoCo home pose](../../docs-assets/simulation/go1.png)

Go1 has 12 driven joints and a free trunk. Your task is a small posture change while observing the trunk and foot frames. This is a standing experiment. It does not include a gait generator.

## Read the launch file before starting it

Follow [robot.launch.py](../../robots/mrs_sim/robot.launch.py) from `generate_launch_description` to `configure`. Use the [run-terminal setup](02-reference-simulation.md), then in A run the following.

```bash
ros2 launch mrs_sim robot.launch.py --show-args
ros2 launch mrs_sim robot.launch.py robot:=go1 controller:=true rviz:=true
```

Omit `rviz:=true` for headless use. Add `viewer:=true` to see the physical scene as well. The launch loads [go1.yaml](../../robots/mrs_models/go1.yaml), resolves the cached scene, passes different parameter subsets to two executables and loads [go1.urdf](../../robots/mrs_models/go1.urdf) into the state publisher. This YAML is an input to the launch script. The [ROS parameter file in Lesson 3.5](../03-ros2/05-parameters-and-launch.md) instead uses the `ros__parameters` structure.

```bash
# B
ros2 param get /go1/controller speed
ros2 param get /go1/simulator actuator_names
ros2 param get /go1/simulator scene
ros2 topic echo /go1/base_pose --once
ros2 run tf2_ros tf2_echo trunk FR
```

In RViz select `world` as the fixed frame. If no model appears, inspect `/go1/robot_description` and the RobotModel description topic. Switch to `trunk`. Which apparent motion disappears? Explain why a floating base contributes seven position coordinates and six velocity coordinates while requiring zero motor commands.

![Go1 in RViz with the world grid and four foot markers](../../docs-assets/simulation/rviz-go1.png)

*RViz screenshot from the same ROS 2 launch. Each orange marker represents a foot site. Compare [all four robots in RViz and MuJoCo](../../robots/mrs_models/README.md).*

## Trace one front leg

In C set a small reference, watch the change in the `FR` foot relative to the trunk, then restore the nominal hip angle.

```bash
ros2 topic pub --once /go1/target sensor_msgs/msg/JointState \
  "{name: [FR_hip_joint], position: [0.05]}"
ros2 topic echo /go1/joint_states --once
ros2 topic pub --once /go1/target sensor_msgs/msg/JointState \
  "{name: [FR_hip_joint], position: [0.0]}"
```

Locate the actuator transmission and position and velocity addresses in [plant.hpp](../../robots/mrs_sim/plant.hpp). A motor index of zero refers to the first driven joint. The first element of `qpos` instead describes the floating base. Predict which signal a naive index-based implementation would report.

## Repeat a movement test on each robot

Stop the previous launch. Repeat the pair of commands below for `go1`, `ur5e`, `fr3` and `diff_drive`, one robot at a time. Change the ID in **both** terminals.

```bash
# A
ros2 launch mrs_sim robot.launch.py robot:=go1 controller:=true
```

```bash
# B
python3 "$LAB/tools/check_robot.py" go1
```

Read [check_robot.py](../../tools/check_robot.py). It sends a small request, checks both the intermediate command and a measured displacement, then restores the reference or stops the wheels. A printed PASS confirms that specific movement. It says nothing about walking stability, collision avoidance or physical hardware readiness.

**Make a launch of your own.** Read the [short FR3 launch](../../examples/robotics/bench.launch.py). Run `ros2 launch "$LAB/examples/robotics/bench.launch.py"` after stopping all other robots. Copy the file to your practice directory and adapt it to start the UR5e with a viewer. Show which argument disables the external controller while leaving the physical model intact.

---

[Module contents](README.md) · [Course overview](../../README.md)
