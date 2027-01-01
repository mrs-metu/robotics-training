"""Observe a joint by name. Report reference, measurement and tracking error in CSV."""
import argparse
import csv
import sys
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import JointState


class Observer(Node):
    def __init__(self, robot, joint, field):
        super().__init__('observe_tracking', namespace=robot)
        self.joint, self.field = joint, field
        self.latest = None
        self.start = time.monotonic()
        self.log = csv.writer(sys.stdout)
        self.log.writerow(['elapsed_s', 'command', 'measured', 'error'])
        self.create_subscription(JointState, 'command', self.on_command, 1)
        self.create_subscription(JointState, 'joint_states', self.on_measurement, 1)

    def read(self, msg):
        if self.joint in msg.name:
            i = msg.name.index(self.joint)
            values = getattr(msg, self.field)
            if i < len(values):
                return values[i]
        return None

    def on_command(self, msg):
        self.latest = self.read(msg)

    def on_measurement(self, msg):
        measured = self.read(msg)
        if measured is not None and self.latest is not None:
            self.log.writerow([time.monotonic() - self.start, self.latest, measured,
                               self.latest - measured])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('robot', choices=['fr3', 'ur5e', 'go1', 'diff_drive'])
    parser.add_argument('joint')
    args = parser.parse_args()
    rclpy.init(args=[])
    node = Observer(args.robot, args.joint, 'velocity' if args.robot == 'diff_drive' else 'position')
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
