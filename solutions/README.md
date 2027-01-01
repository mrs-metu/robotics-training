# Worked solutions · MRS robotics programming

Use these examples after you can reproduce the starting point and explain your own attempt. Leave your exercise branch checked out. From the repository root create an independent reference checkout in a new directory.

```bash
git fetch origin
git worktree add --detach "$HOME/training-reference" origin/solution
cd "$HOME/training-reference"
PYTHONPATH=examples/programming/py/src python3 solutions/encoder_and_geometry.py
g++ -std=c++17 -Wall -Wextra solutions/drive_tests.cpp -o /tmp/mrs_drive_tests
/tmp/mrs_drive_tests
```

Keep your ROS workspace links pointing to your own exercise checkout. The examples below can be read side by side without changing the running system.

## 1.2 and 2.1 · Test the conversion

At 4,096 counts per turn, 512 counts give 2π × 512 / 4096 = π/4 rad. In the existing `test_signed_angles` list add `(512, math.pi / 4)`. The method count stays at three. A signed test also checks the direction. For an encoder configured to 2,048 counts per turn, −512 gives −π/2 and 2,048 gives 2π. [Run the independent checks](encoder_and_geometry.py). To see why staging matters, compare `git diff` with `git diff --cached` immediately before committing.

## 2.4 and 2.5 · Timing and ownership

Protect the state and its timestamp together. Copy them under the same mutex and release the lock before computation or logging. The pair must describe one sample. Use a fixed input sequence when comparing threaded logs. For the first-order unit step, the exact position at 0.2 s is 1 − exp(−0.2/τ). This gives 0.632121 for τ = 0.2 s and 0.393469 for τ = 0.4 s. The index for a timestamp is the timestamp divided by the sampling interval if it lies on the grid.

## 3.5 · Predict the parameter after a restart

Start the angle launch from your usual workspace. In a second prepared terminal try the following.

```bash
ros2 param get /angle_reader offset_rad
ros2 param set /angle_reader offset_rad -0.125
ros2 param get /angle_reader offset_rad
```

Zero ticks should now report −0.1250 rad. Restart the launch. The file restores +0.25 rad. A YAML key that does not match the node name leaves the declared default of 0.0 rad. Inspect the installed YAML with `ros2 pkg prefix --share mrs_reader` if the source and live behavior disagree.

## 4.1 · Add a moving elbow

[Two-link URDF](two_link.urdf) puts a 0.10 m forearm on the end of the 0.20 m first link. In a prepared ROS terminal run the following, then start tf2 in another.

```bash
ros2 launch urdf_tutorial display.launch.py model:="$HOME/training-reference/solutions/two_link.urdf"
# Another terminal
ros2 run tf2_ros tf2_echo base_link tip
```

At shoulder angle zero and elbow +π/2, the tip should be at (0.20, 0.10, 0) m. Shoulder +π/2 and elbow −π/2 give (0.10, 0.20, 0) m. The second link points at the sum of the two angles.

## 4.2–4.4 · Find the actuator

- FR3 joint 4 must stay at or below −0.1169 rad. Joint 6 must stay at or above +0.4398 rad. The zero vector is invalid.
- UR5e maps `elbow_joint` to `elbow`. Its accepted command is approximately ±π rad. The actuator name and message name serve different lookups.
- Go1 has 7 + 12 position coordinates and 6 + 12 velocity coordinates. The free joint contributes a quaternion for attitude. Its six velocity coordinates include three angular rates. Use the MuJoCo joint addresses. The foot starts 0.27 − 0.264806 = 0.005194 m above the floor.

## 4.4b · Curvature and wheel limits

At 0.20 m/s and 1 rad/s with a 0.24 m track, the wheel requests are 1.6 and 6.4 rad/s. Multiplying both inputs by two would request 3.2 and 12.8. Multiply both by 12 / 12.8 to get 3.0 and 12.0, preserving curvature. For a 0.30 m track, a pure 1 rad/s turn requires −3 and +3 rad/s. If only the physical width changes and the commands stay at ±2.4, ideal yaw drops to 0.8 rad/s. [Test the actual C++ policy](drive_tests.cpp).

## 4.5 · Separate a reference ramp from a motor response

At 0.30 rad/s, a 0.15 rad change needs 0.50 s. Halving the speed doubles the ideal ramp time. Each 5 ms update at the original speed changes the reference by up to 0.0015 rad. The 0.20 rad lag condition can hold a step if the lag would increase. The motor and observer introduce additional delay. The two times should be measured separately.

## 4.7 · Replace only the controller

Launch `ros2 launch mrs_sim robot.launch.py robot:=fr3 controller:=false` in a prepared simulation terminal. Compile the [independent reference controller](fr3_reference.cpp) with the [build file](CMakeLists.txt) from a second prepared shell. Both shells must use the same isolated simulation domain. Start from reset, with no hardware driver or other command publisher present.

```bash
cd "$HOME/training-reference"
cmake -S solutions -B build/reference
cmake --build build/reference
./build/reference/fr3_reference
```

The reference changes only joint 1 by 0.05 rad, waits for the measured displacement, then returns the reference to the nominal value. It exits when the return motion is observed. Check `/fr3/command_fresh` after 250 ms. The simulator should remain alive. This finite experiment assumes the shipped reset pose and a single device.
