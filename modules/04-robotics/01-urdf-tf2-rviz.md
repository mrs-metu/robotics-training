# 4.1 · Trace a moving joint from URDF to RViz

By the end of this module you will command a two-joint arm, record the response, change one component and demonstrate a measurable effect. You will use two separate experiments. The official ROS 2 Jazzy demo connects an external controller to a MuJoCo simulation. A standalone MuJoCo model lets you check a physical law on one joint. Both work without access to the lab repository.

## Follow a joint through the system

Use Ubuntu 24.04 and the installation from Module 1. Start each ROS terminal in the repository root with the Python virtual environment **inactive**. Repeat this setup in each new ROS terminal throughout the module.

```bash
export LAB="$PWD"
source /opt/ros/jazzy/setup.bash
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_DOMAIN_ID=46
```

In terminal A, start the movable robot from the URDF tutorial.

```bash
ros2 launch urdf_tutorial display.launch.py model:=urdf/06-flexible.urdf
```

In terminal B, take a sample. Move one slider and take a second sample.

```bash
ros2 topic echo /joint_states --once
```

Which entry in `name` corresponds to the changed value in `position`? Enable **RobotModel** and **TF** in RViz. The slider supplies an angle. The `robot_state_publisher` node uses this angle and the robot description to calculate frame transforms. RViz draws the result. You have specified a configuration without simulating a motor.

## Build a one-joint arm

Stop the tutorial launch with Ctrl+C. Open [arm.urdf](../../examples/robotics/arm.urdf). Identify the base, the moving link, the revolute joint and the fixed tip frame. Draw the 0.20 m link at zero angle before opening it in RViz.

```bash
ros2 launch urdf_tutorial display.launch.py model:="$LAB/examples/robotics/arm.urdf"
```

Set **Fixed Frame** to `base_link`. In terminal B, watch the position of the tip in that frame.

```bash
ros2 run tf2_ros tf2_echo base_link tip
```

| Joint angle | Expected tip translation in metres |
|---|---|
| 0 rad | Approximately [0.20, 0, 0] |
| +1.57 rad | Approximately [0, 0.20, 0] |

![Three poses of the 0.20 m arm. At 45 degrees the tip is 0.141 m from each axis.](../../docs-assets/simulation/arm-transform.png)

*Top view drawn to scale from the URDF. The visual centre lies halfway along the link. The orange point marks the origin of the tip frame. Set the slider near 0.785 rad and compare the tf2 translation with the 45° prediction.*

**Try a change.** Lengthen the link to 0.30 m. Update the box length, its visual centre and the fixed transform to the tip. Restart the launch and check both poses. If the box moves but the tip frame stays in the old location, which description did you miss?

**Build independently.** Add a second moving joint at the first link's distal end and attach the tip to the new link. Predict a pose, test it with tf2 and explain any discrepancy. This URDF is a visual model. The next lesson uses a separate simulated robot.

---

[Module contents](README.md) · [Course overview](../../README.md)
