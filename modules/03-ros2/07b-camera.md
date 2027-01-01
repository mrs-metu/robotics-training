# 3.7.2 · Connect a webcam and track a red marker

**Goal** · Publish an image, convert it back to an OpenCV array and plot a position in pixels. Start with the repeatable simulation. It works in Docker without access to a camera.

## Check the measurement before starting ROS nodes

Open four Ubuntu Bash terminals with the course virtual environment inactive.

**A** — Start at the course root. Run the [image check](../../tools/check_image.py) from [Lesson 1.6](../01-environment/06-check-the-environment.md) to verify that OpenCV, NumPy and the ROS image libraries can exchange pixels. Your OpenCV version may differ.

```console
$ cd ~/git/robotics_tutorials
(no output)
```

```console
$ python3 tools/check_image.py
ROS, rqt and Qt imports passed
OpenCV 4.6.0
ROS image: 3 x 2 pixels, bgr8
All pixels matched
```

Move into the folder containing the three camera programs.

```console
$ cd examples/vision
(no output)
```

Now run the [marker test](../../examples/vision/marker.py). It checks 36 positions, a return to the start and an empty frame. Read the color thresholds in `red_center_x`. Why is the red channel last in a BGR image?

```console
$ python3 marker.py
36 positions, wraparound and missing target verified.
```

## Inspect the live pipeline

**A** — Start the [publisher](../../examples/vision/camera.py). Check for the word `simulation`. It prints once and keeps sending frames. Leave it running.

```console
$ python3 camera.py
[INFO] […] [lab_camera]: Publishing simulation on /camera/image_raw
```

**B** — Enter the same folder.

```console
$ cd ~/git/robotics_tutorials/examples/vision
(no output)
```

Start the [tracker](../../examples/vision/tracker.py). It receives images, finds red pixels and publishes their mean column. It sends the number to a topic without printing it. Keep B running.

```console
$ python3 tracker.py
(running silently)
```

**C** — Start rqt. In Docker open the desktop forwarded on port 6080. If you have no GUI, proceed to D.

```console
$ rqt
(running silently)
```

Open **Plugins → Visualization → Image View** and select `/camera/image_raw`. Add **Plugins → Visualization → Plot** and enter `/marker/x_px/data`, then press **+**. Watch what happens to the plot when the square reaches the right edge.

**D** — Inspect one frame. `--no-arr` hides the long array of pixel values. Look for the time, frame ID, dimensions and encoding. Your timestamp will differ.

```console
$ ros2 topic echo /camera/image_raw --once --no-arr
header:
  stamp:
    sec: 1798802302
    nanosec: 394603169
  frame_id: camera_optical_frame
height: 240
width: 320
encoding: bgr8
is_bigendian: 0
step: 960
data: '<sequence type: uint8, length: 230400>'
---
```

There are 320 pixels per row and three bytes per pixel. That gives 960 bytes per row, reported as `step`. Multiply by 240 rows and compare your answer with `length`.

**D** — Measure the rate of position updates. Look for about 10 Hz in simulation. Stop measuring with **Ctrl+C in D only** after several lines.

```console
$ ros2 topic hz /marker/x_px
average rate: 9.994
    min: 0.098s max: 0.102s std dev: 0.00130s window: 11
…
```

Read a few positions directly, especially if you have no GUI. Press **Ctrl+C in D** when you have seen the position wrap around.

```console
$ ros2 topic echo /marker/x_px
data: 292.0
---
data: 300.0
---
data: 20.0
---
…
```

The red square advances eight pixels per frame from column 20 to 300, then returns to 20. Expect a rising trace with a drop about every **3.6 seconds**. Explain why a newly connected subscriber may first see a different value.

![A ROS image from the simulation with a red square at column 220 and row 120](../../docs-assets/ros2/camera-frame.png)

*Captured on `/camera/image_raw` at 320 × 240 pixels. The square’s center is (220, 120) measured from the top left. The tracker reported `220.0` on `/marker/x_px`.*

## Switch only the image source

**Optional on Ubuntu with an accessible webcam.** Stop the simulated publisher with **Ctrl+C in A**. Keep B and C running. The course container does not expose a host webcam by default. If you have no camera, continue with the simulation.

**A** — Ask Ubuntu for video device names. Yours may differ and one camera can have more than one entry.

```console
$ v4l2-ctl --list-devices
Integrated Camera (usb-…):
    /dev/video0
    /dev/video1
```

Choose the capture device. For `/dev/video0` use `device:=0`. Replace the number for your computer. Before starting, aim at a plain background and keep people and private material out of view. The node sends live frames to ROS subscribers. Use a private practice network for this exercise.

```console
$ python3 camera.py --ros-args -p device:=0
[INFO] […] [lab_camera]: Publishing /dev/video0 on /camera/image_raw
```

Move a red object to the right and watch the column increase. The camera frames are resized to 320 × 240. The measurement uses the resized image's coordinates. If the device is unavailable, the program reports an error. Start the original simulation command in A to continue.

**Independent check.** Place two red objects in view or add a second square to the simulation. Predict the reported column for two equal areas. Explain why an empty frame produces no new position and how you would distinguish a stale value from a current measurement.

**Finish.** Stop A with **Ctrl+C** to release the camera, stop B the same way and close rqt in C. If a measurement is still running in D, stop it too.

**Jazzy references** · [Image message fields](https://raw.githubusercontent.com/ros2/common_interfaces/jazzy/sensor_msgs/msg/Image.msg) · [cv_bridge](https://index.ros.org/p/cv_bridge/#jazzy) · [rqt Image View](https://index.ros.org/p/rqt_image_view/#jazzy)

---

[Module contents](README.md) · [Course overview](../../README.md)
