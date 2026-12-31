"""Outer position loop for the two-joint MuJoCo demo. Simulation only."""

import math
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64, Float64MultiArray


class Tracker(Node):
    def __init__(self):
        super().__init__("tracker")
        self.declare_parameter("target", [0.40, -0.30])
        self.declare_parameter("gain", 0.25)
        self.q = None
        self.last = 0.0
        self.sub = self.create_subscription(
            JointState, "joint_states", self.read_state, qos_profile_sensor_data)
        self.command = self.create_publisher(
            Float64MultiArray, "position_controller/commands", 10)
        self.error = self.create_publisher(Float64, "max_error_rad", 10)
        self.timer = self.create_timer(0.05, self.update)

    def read_state(self, msg):
        # The state broadcaster may also include the gripper.
        pos = dict(zip(msg.name, msg.position))
        if not all(math.isfinite(pos.get(k, math.nan)) for k in ("joint1", "joint2")):
            self.q = None
            return
        self.q = [pos["joint1"], pos["joint2"]]
        self.last = time.monotonic()

    def update(self):
        # Silence the outer loop when local reception stops.
        if self.q is None or time.monotonic() - self.last > 0.25:
            return
        target = self.get_parameter("target").value
        gain = self.get_parameter("gain").value
        if len(target) != 2 or not all(abs(v) <= 0.5 for v in target):
            return
        if not 0.0 < gain <= 1.0:
            return
        # Send an absolute position after clipping the proposed increment.
        e = [goal - q for goal, q in zip(target, self.q)]
        cmd = [q + max(-0.03, min(0.03, gain * err))
               for q, err in zip(self.q, e)]
        self.command.publish(Float64MultiArray(data=cmd))
        self.error.publish(Float64(data=max(map(abs, e))))


def main():
    rclpy.init()
    node = Tracker()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()
