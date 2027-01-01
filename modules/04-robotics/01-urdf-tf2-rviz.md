# 4.1 · Turn the FR3 base and measure the tool position in RViz

Turn the first joint of a Franka Research 3 arm through 90°. Can you predict where the **tool mounting point** will end up? You will move one slider, find its value in a ROS message and measure the change in the tool’s coordinates. Then you will add a 50 mm probe to the wrist.

![Franka Research 3 at its home pose. Follow the white arm from its base to the mounting flange on the right.](../../docs-assets/simulation/fr3.png)

*The FR3 in MuJoCo. In RViz, the seven joints move the same arm using its URDF and the meshes included in this repository. Look for the round flange where a tool would attach.*

<!-- fr3-preview -->

## Open the arm

Use two Ubuntu terminals. ROS 2 Jazzy loads when Bash starts. For this lesson the repository already contains the complete arm description. You can use it before building any simulation packages or downloading meshes. Keep hardware drivers disconnected.

**Terminal A** · Start in the course folder.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

Start the [FR3 viewer](../../examples/robotics/fr3_view.launch.py). Leave it running. The three process numbers will differ.

```console
$ ros2 launch examples/robotics/fr3_view.launch.py
…
[INFO] [robot_state_publisher-1]: process started with pid [45]
[INFO] [joint_state_publisher_gui-2]: process started with pid [47]
[INFO] [rviz2-3]: process started with pid [49]
…
```

Arrange the windows side by side. **RViz** draws the robot. **Joint State Publisher** provides one slider for each moving joint. Press **Center** to restore the starting angles if you moved a slider. In Docker, view the windows on the [container desktop](../01-environment/02a-clone-the-course.md).

![RViz and the seven Joint State Publisher sliders. The orange attachment point is on the left of this view and fr3_joint1 reads zero.](../../docs-assets/simulation/fr3-home.png)

*Actual ROS 2 Jazzy windows. Find the base and elbow in both views. In RViz a small orange sphere marks the tool mounting point just below the flange.*

## Read the arm description

Open [fr3.urdf](../../robots/mrs_models/fr3.urdf) in VS Code. **URDF** stands for Unified Robot Description Format. It describes a robot as a tree of rigid parts, called **links**, joined by **joints**. Search for `fr3_joint1`.

```xml
<joint name="fr3_joint1" type="revolute">
  <parent link="fr3_link0" />
  <child link="fr3_link1" />
  <origin xyz="0 0 0.333" rpy="0 0 0" />
  <axis xyz="0 0 1" />
  <limit lower="-2.9007" upper="2.9007" effort="87" velocity="0.3" />
  <dynamics damping="0.21" friction="1.137" />
</joint>
```

- `revolute` means the child turns about one axis. The parent stays on the base side of the joint.
- `origin` places the joint 0.333 m above the parent origin. The three `rpy` numbers give roll, pitch and yaw in radians.
- `axis` points along positive z. Looking down from above, a positive angle rotates the arm counterclockwise.
- `lower` and `upper` bound this angle. The slider uses these limits.

A **frame** is an origin and three coordinate axes attached to a part. Find the frame `attachment_site` near the end of the file. Which joint fixes it to the wrist? In [fr3.yaml](../../robots/mrs_models/fr3.yaml), compare `home` with the seven sliders. Why do joints 4 and 6 begin away from zero?

## Find the part RViz draws

In the same URDF search for `<link name="fr3_link1">`. Inside `<visual>`, find `fr3_link1_white.stl` and follow its path to the [FR3 mesh folder](../../robots/mrs_models/meshes/fr3/). An STL file contains the triangles that describe the surface of a part. Its pose is relative to the link. A fixed joint can attach a second mesh to the same rigid part. The FR3 uses this to display details in different colours without adding another slider.

| Inside a link | What it describes | What to look for |
|---|---|---|
| `visual` | The surface RViz draws | Mesh filename, origin and material |
| `collision` | The shape used for contact checks | Geometry and its placement |
| `inertial` | How mass is distributed | Mass in kg, centre of mass in metres and inertia in kg·m² |

In RViz expand **Training robot** if needed in the **Displays** panel. Clear **Visual Enabled** and tick **Collision Enabled**. Which details disappear? Restore the visual view. Neither switch changes the joint readings. RViz displays a pose. In the next lesson MuJoCo will compute motion from its own XML model.

The viewer reads the meshes in your checkout directly. The simulation launch later uses the installed `mrs_models` package. If you see a missing mesh error, compare the filename in the URDF with the file in your checkout.

## Measure before moving

**Terminal B** · Read one message from the sliders.

```console
$ ros2 topic echo /joint_states --once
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

Pair each name with the value at the same index. Here the first entry is `fr3_joint1` in radians. The slider generates these values. No motor or physics engine runs in this lesson.

The `robot_state_publisher` node combines the joint angles with the URDF to locate each link. **tf2** lets you ask where one frame is relative to another. Read the location of `attachment_site` in `base_link` coordinates.

```console
$ ros2 run tf2_ros tf2_echo base_link attachment_site
…
- Translation: [0.554, 0.000, 0.624]
…
```

Leave B running. A brief wait for the first transform is normal. The translation gives x, y and z in metres. The tool begins about 55.45 cm along +x and 62.45 cm above the base. The GUI rounds joint angles to slider steps and tf2 displays three decimals. Sub-millimetre differences from the exact home pose are expected.

## Turn just the base

Before moving, write down which coordinate should **stay constant** for rotation about z. Drag only `fr3_joint1` to the right until it reads approximately **1.57 rad**. Watch the orange marker and B together.

![The same RViz camera after the first FR3 joint rotates by a quarter turn. The orange marker is now on the right.](../../docs-assets/simulation/fr3-turn.png)

*The first slider reads 1.570. All six other sliders have their starting values. The base stays in place.*

| First joint angle | Tool x (m) | Tool y (m) | Tool z (m) |
|---|---:|---:|---:|
| 0° · 0 rad | 0.554 | 0.000 | 0.624 |
| 45° · 0.785 rad | 0.392 | 0.392 | 0.624 |
| 90° · 1.571 rad | 0.000 | 0.554 | 0.624 |

These are approximate values. Every link downstream of joint 1 turns with it. The tool traces a circle of radius `r` at a fixed height, so `x = r cos(q)` and `y = r sin(q)`. Try 45°. A small slider error can change the last few millimetres.

Stop tf2 in B with **Ctrl+C**. Repeat the earlier `ros2 topic echo` command. Identify the changed joint and its displayed angle. If the grid is empty, check that the RViz fixed frame is `base_link` and that the slider window has seven joints.

## Add a 50 mm probe

Stop A. On your exercise branch, insert the following inside `fr3.urdf` immediately before `</robot>`. This adds a visible blue tip 0.050 m along the mounting frame’s own +z axis.

```xml
<link name="probe_tip">
  <visual>
    <geometry><sphere radius="0.012"/></geometry>
    <material name="probe_blue"><color rgba="0.15 0.65 1 1"/></material>
  </visual>
</link>
<joint name="mount_to_probe" type="fixed">
  <parent link="attachment_site"/>
  <child link="probe_tip"/>
  <origin xyz="0 0 0.050"/>
</joint>
```

Save and repeat the launch in A. This viewer reads the file directly. Find the smaller sphere below the orange marker. A fixed joint adds a frame and **no new slider**.

![RViz after the URDF edit. A small blue sphere appears just below the orange mounting point. The seven sliders are unchanged.](../../docs-assets/simulation/fr3-probe.png)

*The blue sphere marks the probe tip. This URDF edit adds a visual and a frame. The MuJoCo model still has the original mass and contact geometry.*

In B, check its position in the mounting frame.

```console
$ ros2 run tf2_ros tf2_echo attachment_site probe_tip
…
- Translation: [0.000, 0.000, 0.050]
…
```

Stop B with **Ctrl+C** and change the reference frame.

```console
$ ros2 run tf2_ros tf2_echo base_link probe_tip
…
- Translation: [0.554, 0.000, 0.574]
…
```

**Explain the sign.** The mounting frame points down at home. The probe moves 50 mm along its local +z, reducing its height above the base by 50 mm. Turn joint 1 again. Which of the two translations changes? Save your work in Git, then stop B and A before [running the physics simulation](02-reference-simulation.md).

**Extra practice.** The [single-link arm](../../examples/robotics/arm.urdf) reduces the same geometry to a 0.20 m bar. Add a second moving link of length 0.10 m, predict the position at a bent elbow and compare with the two-link example on the `solution` branch.

---

[Module contents](README.md) · [Course overview](../../README.md)
