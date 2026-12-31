# 4.7 · Replace the demo with a lab simulation

You can complete this lesson with the public Jazzy demo. Prepare a short interface map using the installed example. Leave the lab-specific entries **unverified** until the lab provides a repository, a revision and instructions for running its simulator. You do not need access to a physical robot.

## Trace the public example

```bash
share=$(ros2 pkg prefix --share mujoco_ros2_control_demos)
ros2 launch mujoco_ros2_control_demos 01_basic_robot.launch.py --show-args
less "$share/launch/01_basic_robot.launch.py"
less "$share/config/controllers.yaml"
less "$share/demo_resources/robot/test_robot.xml"
less "$share/demo_resources/scenes/scene.xml"
```

Record the corresponding file, setting or observed interface in your own notes. Include a source path or a runtime command for each entry.

| Public example | Find in the lab project when available | Verification |
|---|---|---|
| `01_basic_robot.launch.py` | Simulation package, launch file and mode selection | Use `--show-args` and read the launch source to confirm that only simulated hardware starts. |
| `demo_resources/robot/test_robot.xml` | MJCF robot and scene | Check joint axes, limits, masses and inertias. |
| URDF and `robot_state_publisher` | Robot description, base and tool frames | Compare the zero pose in tf2 and RViz. |
| `config/controllers.yaml` | Controller types, active interfaces and joint order | Distinguish position, velocity and effort. |
| `/joint_states` | Feedback topic, type and clock | Match joints by name. Measure the update rate and check timestamps. |
| `/position_controller/commands` | Input topic, type, units and order | Remap only when the message semantics match. Otherwise implement and test a conversion. |
| [track.py](../../examples/robotics/track.py) and bags | Control node and experiment directory | Point to the commanded value in the source and its measured effect in a recording. |

## Replace the simulator in stages

1. Preserve a baseline run from Section 4.5. Stop the public demo and all command publishers. Create a new Git branch for your changes.
2. Once you have the lab project, follow its build and sourcing instructions. Identify its simulation-only configuration. Keep the tracker disabled. If you cannot confirm the mode, stop here.
3. Launch the lab simulation by itself. Examine the graph, controller interfaces, joint limits and a sample of feedback. Update the interface map with observed values.
4. In a copy of [bench.launch.py](../../examples/robotics/bench.launch.py), replace the included demo package, launch file and arguments. Remove the tracker action until you have checked feedback and the exact command contract.
5. Adapt your controller to the verified names, dimensions, units, limits, timing and interface. A topic remap cannot turn an angle into a torque. Connect only to the lab simulator with one command publisher. Test a small change within its documented range and compare a new recording with the baseline.

## Add one feature

If you are using only the public example, choose the virtual encoder or standalone physics exercise. Keep installed files under `/opt/ros` unchanged. Use your own source branch for modifications. Change one factor at a time and show the result in a plot or a numerical test.

- **Camera.** Define a fixed camera link in URDF and a matching camera in MJCF. Configure `CameraPlugin`. Discover the image and calibration topics from the graph, checking names such as `/camera/color` and `/camera/camera_info` instead of assuming them. Verify the image in rqt Image View. A visual mesh alone cannot produce images.
- **Virtual encoder.** Quantize an angle to the nearest count at 4,096 counts per revolution. Record raw and quantized signals separately. Compare the largest absolute difference with the half-count bound of π/4,096 rad.
- **Actuator.** Start `ros2 launch mujoco_ros2_control_demos 03_pid_control.launch.py` in isolation. Inspect the active command interface and the gains in `config/mujoco_pid.yaml`. Trace the MJCF motor to its ROS joint. Never send the earlier position commands to an effort interface.
- **Custom physics.** Add the dipole from [magnet.py](../../examples/robotics/magnet.py) to a simulation loop you control. Find the degree-of-freedom index from the named hinge. Recompute the total external torque each step, preserving other contributions without accumulating the previous magnetic torque. Repeat the zero-field check.

---

[Module contents](README.md) · [Course overview](../../README.md)
