"""Read the latest offset for each sample so edits take effect during a run."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class AngleReader(Node):
    def __init__(self):
        super().__init__('angle_reader')
        self.declare_parameter('offset_rad', 0.0)
        self.subscription = self.create_subscription(
            Float64, 'angle_rad', self.on_angle, 10
        )

    def on_angle(self, msg):
        offset = self.get_parameter('offset_rad').value
        self.get_logger().info(f'{msg.data + offset:.4f} rad')


def main(args=None):
    rclpy.init(args=args)
    node = AngleReader()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
