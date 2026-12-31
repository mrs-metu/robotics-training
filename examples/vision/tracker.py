"""Convert a ROS image to BGR and publish one horizontal pixel measurement."""

import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import Float64

from marker import red_center_x


class Tracker(Node):
    def __init__(self):
        super().__init__("red_tracker")
        self.bridge = CvBridge()
        self.publisher = self.create_publisher(Float64, "/marker/x_px", 2)
        self.subscription = self.create_subscription(
            Image, "/camera/image_raw", self.on_image, 2
        )

    def on_image(self, message):
        frame = self.bridge.imgmsg_to_cv2(message, desired_encoding="bgr8")
        x = red_center_x(frame)
        if x is not None:
            self.publisher.publish(Float64(data=x))


def main():
    rclpy.init()
    node = Tracker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
