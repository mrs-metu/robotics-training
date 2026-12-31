# 3.7b · Connect a webcam and track a red marker

**Goal** · Publish an image, convert it back to an OpenCV array and plot a position in pixels. Start with the repeatable simulation. It works in Docker without access to a camera.

## Check the measurement before starting ROS nodes

Open four [prepared ROS terminals](../01-environment/06-check-the-environment.md) with the course virtual environment inactive. In A, verify the system packages from [Lesson 1.5](../01-environment/05-install-ros.md) and run the [marker test](../../examples/vision/marker.py).

```bash
/usr/bin/python3 -c "import cv2, cv_bridge, rclpy, numpy; print(cv2.__version__)"
/usr/bin/python3 "$LAB/examples/vision/marker.py"
```

The test checks 36 positions, a return to the start and an empty frame. Read the color thresholds in `red_center_x`. Why is the red channel last in a BGR image?

## Inspect the live pipeline

| Terminal | Command | What to observe |
|---|---|---|
| A | `/usr/bin/python3 "$LAB/examples/vision/camera.py"` | The [publisher](../../examples/vision/camera.py) reports simulation mode. |
| B | `/usr/bin/python3 "$LAB/examples/vision/tracker.py"` | The [tracker](../../examples/vision/tracker.py) waits for images and publishes the mean column of the red pixels. |
| C | `rqt` | Open **Plugins → Visualization → Image View** and select `/camera/image_raw`. Add **Plot** and enter `/marker/x_px/data`, then press **+**. |
| D | `ros2 topic echo /camera/image_raw --once --no-arr` | Check the frame ID, time, 320 × 240 dimensions, `bgr8` encoding and 960 bytes per row. |
| D | `ros2 topic hz /marker/x_px` | Expect about 10 Hz in simulation. Stop the measurement with Ctrl+C. |

The red square advances eight pixels per frame from column 20 to 300, then returns to 20. Expect a rising trace with a drop about every **3.6 seconds**. Explain why a newly connected subscriber may first see a different value. If the GUI is unavailable, inspect a few values with `ros2 topic echo /marker/x_px`.

![A ROS image from the simulation with a red square at column 220 and row 120](../../docs-assets/ros2/camera-frame.png)

*Captured on `/camera/image_raw` at 320 × 240 pixels. The square’s center is (220, 120) measured from the top left. The tracker reported `220.0` on `/marker/x_px`.*

## Switch only the image source

On Ubuntu with an accessible webcam, stop A. Keep B and C running. In A, use `v4l2-ctl --list-devices` to find a capture device. For `/dev/video0`, run the following command. Substitute the correct index for your computer.

```bash
/usr/bin/python3 "$LAB/examples/vision/camera.py" --ros-args -p device:=0
```

Use a red object against a plain background. Keep people and private material out of view. The node publishes live images to the local ROS domain without saving them. Move the object right and watch the column increase. The camera frames are resized to 320 × 240. The measurement is in that resized image’s coordinates.

If the device is unavailable or Docker cannot see it, run A without the device argument again. The course container does not expose a host webcam by default. An unavailable device produces an error so you can distinguish live and simulated data. Stop the publisher with Ctrl+C to release the camera. Stop B and close rqt.

**Independent check.** Place two red objects in view or add a second square to the simulation. Predict the reported column for two equal areas. Explain why an empty frame produces no new position and how you would distinguish a stale value from a current measurement.

**Jazzy references** · [Image message fields](https://raw.githubusercontent.com/ros2/common_interfaces/jazzy/sensor_msgs/msg/Image.msg) · [cv_bridge](https://index.ros.org/p/cv_bridge/#jazzy) · [rqt Image View](https://index.ros.org/p/rqt_image_view/#jazzy)

---

[Module contents](README.md) · [Course overview](../../README.md)
