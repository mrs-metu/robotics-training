# FR3, UR5e and Go1 model lab

**Which file defines a joint?** Start from one joint name in the YAML. Find its parent and child in the URDF, then find the motor that drives it in the MuJoCo XML. The three files serve different purposes.

| Robot | ROS description and geometry | Joint and actuator mapping | MuJoCo home pose |
|---|---|---|---|
| Franka Research 3 | [fr3.urdf](fr3.urdf) | [fr3.yaml](fr3.yaml) | [View FR3](../../docs-assets/simulation/fr3.png) |
| Universal Robots UR5e | [ur5e.urdf](ur5e.urdf) | [ur5e.yaml](ur5e.yaml) | [View UR5e](../../docs-assets/simulation/ur5e.png) |
| Unitree Go1 | [go1.urdf](go1.urdf) | [go1.yaml](go1.yaml) | [View Go1](../../docs-assets/simulation/go1.png) |

The URDFs use local [STL meshes](meshes/) derived from the same pinned scenes. The meshes ship with the Git checkout. You can [open the FR3 in RViz](../../modules/04-robotics/01-urdf-tf2-rviz.md) immediately. For the simulation launch, build and source the workspace as shown in [Lesson 4.2](../../modules/04-robotics/02-reference-simulation.md). Each `package://mrs_models/meshes/` URI then resolves inside the installed package.

The [two-wheel car](diff_drive.xml) is built locally and needs no model download.

## Fetch the scenes once

From the course repository root, use Python 3.12. This step only needs the standard library.

```console
$ python3 robots/mrs_models/fetch_models.py
fr3: checking 39 files...
Verified /home/ada/.cache/mrs_models/fr3/scene.xml
…
```

Verify the local cache.

```console
$ python3 robots/mrs_models/fetch_models.py --check
…
Verified /home/ada/.cache/mrs_models/go1/scene.xml
```

The first command downloads about 72 MiB into `~/.cache/mrs_models`. To fetch one robot, append `fr3`, `ur5e` or `go1`. The second command verifies the [file hashes](SHA256SUMS) offline. Give both commands the same robot names. The default is all three. In Docker, use the same home directory or a persistent volume between sessions.

Open `~/.cache/mrs_models/ur5e/scene.xml` and follow the include to `ur5e.xml`. The scene adds a floor, lighting and a camera view. The included robot defines links, inertia, collisions, actuators and the home keyframe. Edit a separate copy of the entire robot folder for experiments. If a cached file changes, the downloader stops and tells you which file to move aside before retrying.

## Read the command boundary

The three models each expose a low-level **position servo** per actuated joint. The external ROS 2 controller chooses a position target in radians. MuJoCo converts that target to a bounded actuator force at each physics step. Keep inverse kinematics, inverse dynamics, impedance calculations and trajectory generation in the controller process. A torque command would require a different actuator model and command interface.

In each YAML file, index `i` connects `joints[i]` to `actuator_names[i]`. The corresponding `home`, `lower` and `upper` values are the initial target and accepted reference range in radians. The exercise uses a reference slew rate of 0.30 rad/s. The URDF velocity field records this course setting. Use these descriptions for simulation exercises only.

| Robot | Inspect | Predict before running |
|---|---|---|
| FR3 | Check `fr3_joint4` and `fr3_joint6` in the XML and YAML. | Can a seven-element vector of zeros represent a valid pose? Identify both violations. |
| UR5e | Trace `elbow_joint` to the `elbow` actuator, including its inherited defaults. | Which command has a narrower range than its neighbors? What goes wrong if the code assumes identical joint and actuator names? |
| Go1 | Follow `FR_hip_joint`, `FR_thigh_joint`, `FR_calf_joint`. Repeat for FL, RR and RL. | Why are there 19 position coordinates, 18 velocity coordinates and only 12 actuator commands? |

Go1's floating trunk contributes three translations, four quaternion components in MuJoCo order `w x y z` and six velocity components. Its home pose starts at 0.27 m above the world origin. Use the joint's position and velocity addresses to read each leg measurement. The actuator index alone cannot locate it.

## Check a frame in RViz

The URDFs preserve the joint axes, body transforms and named measurement sites. Each robot description also supplies visual geometry, collision geometry and inertia. Inspect them link by link. MuJoCo uses the full scene for dynamics. With the corresponding ROS simulation and `robot_state_publisher` active, set the RViz fixed frame to the first frame below. Run one matching command in a sourced ROS terminal.

For either arm, inspect the attachment point. This example shows the FR3 under gravity.

```console
$ ros2 run tf2_ros tf2_echo base_link attachment_site
…
- Translation: [0.556, -0.000, 0.619]
…
```

For Go1, inspect the foot relative to the trunk.

```console
$ ros2 run tf2_ros tf2_echo trunk FR
…
- Translation: [0.196, -0.129, -0.256]
…
```

Stop the repeating output with **Ctrl+C**.

The following positions are measured at the exact `home` keyframe **before** the first physics step. The live values will shift under gravity, motor tracking error and contact. Compare the correct reference frames before diagnosing a difference.

| Robot | Reference frame | Measured frame | Reset position x, y, z (m) |
|---|---|---|---|
| FR3 | `base_link` | `attachment_site` | 0.554499, 0.000000, 0.624502 |
| UR5e | `base_link` | `attachment_site` | −0.133998, 0.491999, 0.488000 |
| Go1 | `trunk` | `FR` | 0.188100, −0.126750, −0.264806 |

For Go1, `FR` is the front-right foot site. Its initial world height is about 0.00519 m. A whole-body world view also needs a moving transform from the world to `trunk`. Joint states alone describe only motion relative to the trunk.

## Compare the two views

These are actual RViz captures from ROS 2 Jazzy with the course launch file. On the right RViz loads the meshes or car geometry from the URDF. The robot state publisher broadcasts the link transforms calculated from measured angles. In the left column MuJoCo renders the full physics scene. The viewpoints and sampling times differ. Compare joint locations and frames before comparing appearances.

| MuJoCo | RViz |
|---|---|
| ![FR3 in MuJoCo](../../docs-assets/simulation/fr3.png) | ![FR3 in RViz](../../docs-assets/simulation/rviz-fr3.png) |
| ![UR5e in MuJoCo](../../docs-assets/simulation/ur5e.png) | ![UR5e in RViz](../../docs-assets/simulation/rviz-ur5e.png) |
| ![Go1 in MuJoCo](../../docs-assets/simulation/go1.png) | ![Go1 in RViz](../../docs-assets/simulation/rviz-go1.png) |
| ![Two-wheel car in MuJoCo](../../docs-assets/simulation/diff_drive.png) | ![Two-wheel car in RViz](../../docs-assets/simulation/rviz-diff_drive.png) |

## Model sources and notices

The kinematic descriptions, configuration tables and MuJoCo 3.3.7 renders above use the following pinned [Google DeepMind MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a) scenes.

- [Franka Robotics FR3](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/franka_fr3) · Apache 2.0 and included notices
- [Universal Robots UR5e](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/universal_robots_ur5e) · ROS Industrial Consortium, BSD 3-Clause
- [Unitree Go1](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/unitree_go1) · Unitree Robotics, BSD 3-Clause

See [model license texts and modifications](MODEL_LICENSES.txt). Each downloaded folder also contains its original license.
