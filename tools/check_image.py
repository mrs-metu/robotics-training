"""Send a tiny image through the ROS format and compare every pixel."""
import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from python_qt_binding import loadUi
from rqt_gui_py.plugin import Plugin


print("ROS, rqt and Qt imports passed")
image = np.zeros((2, 3, 3), dtype=np.uint8)
image[0, 0] = (0, 0, 255)  # One red pixel in blue, green, red order.
bridge = CvBridge()
message = bridge.cv2_to_imgmsg(image, encoding="bgr8")
restored = bridge.imgmsg_to_cv2(message, "bgr8")
if not np.array_equal(image, restored):
    raise RuntimeError("One or more pixels changed during the conversion")
print(f"OpenCV {cv2.__version__}")
print(f"ROS image: {message.width} x {message.height} pixels, {message.encoding}")
print("All pixels matched")
