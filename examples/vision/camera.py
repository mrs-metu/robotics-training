"""Publish a synthetic pattern by default. A device index opts into webcam use."""

import cv2
import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image

from marker import simulated_frame


class Camera(Node):
    def __init__(self):
        super().__init__("lab_camera")
        self.bridge = CvBridge()
        self.publisher = self.create_publisher(Image, "/camera/image_raw", 2)
        self.index = 0
        self.device = self.declare_parameter("device", -1).value
        self.capture = None
        self.timer = self.create_timer(0.1, self.publish_frame)

    def publish_frame(self):
        if self.device == -1:
            frame = simulated_frame(self.index)
            self.index += 1
        else:
            ok, frame = self.capture.read()
            if not ok:
                raise RuntimeError("No frame received. Check the camera or restart without device.")
            frame = cv2.resize(frame, (320, 240))

        stamp = self.get_clock().now().to_msg()
        message = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
        message.header.stamp = stamp
        message.header.frame_id = "camera_optical_frame"
        self.publisher.publish(message)

    def run(self):
        if self.device < -1:
            raise ValueError("Use -1 for simulation or a nonnegative camera index.")
        if self.device >= 0:
            self.capture = cv2.VideoCapture(self.device, cv2.CAP_V4L2)
            if not self.capture.isOpened():
                raise RuntimeError(f"Cannot open /dev/video{self.device}. Check access or use simulation.")
        mode = "simulation" if self.device == -1 else f"/dev/video{self.device}"
        self.get_logger().info(f"Publishing {mode} on /camera/image_raw")
        rclpy.spin(self)


def main():
    rclpy.init()
    node = Camera()
    try:
        node.run()
    except KeyboardInterrupt:
        pass
    except (ValueError, RuntimeError) as error:
        raise SystemExit(str(error)) from error
    finally:
        if node.capture is not None:
            node.capture.release()
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
