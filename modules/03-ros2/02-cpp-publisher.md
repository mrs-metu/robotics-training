# 3.2 · Read the C++ publisher

Open [angle_source.cpp](../../examples/ros2_ws/src/mrs_source/src/angle_source.cpp). The simulated encoder has 4,096 ticks per revolution. Its initial count is zero.

1. Find `ticks_to_radians`. Identify the input unit, output unit and scale factor.
2. Follow the `AngleSource` constructor. Identify the topic name, message type and timer period.
3. Trace the timer callback in order. Does it advance the encoder before or after publishing?
4. Find the call to `rclcpp::spin` in `main`. Explain how the timer can fire repeatedly even though the main function has no explicit loop.

Before launching anything, write down the first five tick values and their angles. What would change if you halved the step size and kept the same timer period?

## Follow the build target

In [CMakeLists.txt](../../examples/ros2_ws/src/mrs_source/CMakeLists.txt), trace the path from the source file to the installed program.

| Instruction | Check |
|---|---|
| `find_package` | Locate `ament_cmake`, `rclcpp` and `std_msgs`. |
| `add_executable` | Match the source file to the target `angle_source`. |
| `target_compile_features` | Confirm that the compiler uses C++17 or later. |
| `ament_target_dependencies` | Identify the ROS libraries required by the target. |
| `install` | Find the package-specific executable directory under `lib`. |

In the scratch package, recreate this target before the final `ament_package()` call. Keep the plain conversion function separate from the code that publishes the result.

---

[Module contents](README.md) · [Course overview](../../README.md)
