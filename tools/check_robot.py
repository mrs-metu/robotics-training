#!/usr/bin/env python3
"""Test one running MuJoCo example with controller:=true on a simulation-only ROS domain."""

import argparse
import math
from pathlib import Path
import sys
import time

from geometry_msgs.msg import PoseStamped, Twist
import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from sensor_msgs.msg import JointState
from std_msgs.msg import Bool
import yaml


MODELS = Path(__file__).resolve().parents[1] / 'robots' / 'mrs_models'


class RobotCheck(Node):
    def __init__(self, robot):
        super().__init__('check_robot', namespace=f'/{robot}')
        self.model = yaml.safe_load((MODELS / f'{robot}.yaml').read_text())
        self.car = robot == 'diff_drive'
        self.state = self.command = self.base = None
        self.fresh = False
        self.create_subscription(JointState, 'joint_states', self.on_state, 1)
        self.create_subscription(JointState, 'command', self.on_command, 1)
        self.create_subscription(PoseStamped, 'base_pose', self.on_base, 1)
        self.create_subscription(Bool, 'command_fresh', self.on_fresh, 1)
        # Send only a reference to the external controller. Never write /command.
        if self.car:
            self.reference = self.create_publisher(Twist, 'cmd_vel', 1)
        else:
            self.reference = self.create_publisher(JointState, 'target', 1)

    def on_state(self, msg):
        self.state = dict(zip(msg.name, msg.position))

    def on_command(self, msg):
        values = msg.velocity if self.car else msg.position
        self.command = dict(zip(msg.name, values))

    def on_base(self, msg):
        self.base = msg.pose.position

    def on_fresh(self, msg):
        self.fresh = msg.data

    def wait_for(self, condition, error, reference=None):
        # Use wall time so an absent or paused simulator cannot hang this test.
        deadline = time.monotonic() + 10
        next_send = 0
        while time.monotonic() < deadline:
            if reference is not None and time.monotonic() >= next_send:
                self.reference.publish(reference)
                next_send = time.monotonic() + 0.05
            rclpy.spin_once(self, timeout_sec=0.05)
            if condition():
                return
        raise RuntimeError(error)

    def ready(self):
        nodes = self.get_node_names_and_namespaces()
        return (('simulator', self.get_namespace()) in nodes
                and ('controller', self.get_namespace()) in nodes
                and self.reference.get_subscription_count() > 0
                and self.state and self.command and self.fresh
                and (self.base is not None or not self.car))

    def check_car(self):
        wheels = self.model['joints']
        start = self.base
        move = Twist()
        move.linear.x = 0.2  # m/s
        stop = Twist()

        def distance():
            return math.hypot(self.base.x - start.x, self.base.y - start.y)

        def moved():
            return self.fresh and all(self.command[w] > 0 for w in wheels) and distance() > 0.03

        def stopped():
            return self.fresh and all(abs(self.command[w]) < 0.01 for w in wheels)

        try:
            self.wait_for(moved, 'Expected forward wheel commands and 3 cm of travel.', move)
            print(f'{self.get_namespace()} moved {distance():.4f} m')
        finally:
            self.wait_for(stopped, 'Could not verify the wheel stop command.', stop)
        print('PASS · wheel commands stopped')

    def check_joint(self):
        joint = self.model['joints'][0]
        initial = self.state[joint]
        original = self.command[joint]
        direction = 1 if original + 0.08 <= self.model['upper'][0] else -1
        target = original + direction * 0.08  # rad
        move = JointState(name=[joint], position=[target])
        restore = JointState(name=[joint], position=[original])

        def moved():
            at_target = math.isclose(self.command[joint], target, abs_tol=0.01)
            return self.fresh and at_target and direction * (self.state[joint] - initial) > 0.01

        def restored():
            return self.fresh and math.isclose(self.command[joint], original, abs_tol=0.005)

        try:
            self.wait_for(moved, f'No response at {joint}. Check the target and state.', move)
            print(f'{self.get_namespace()} moved {self.state[joint] - initial:.4f} rad at {joint}')
        finally:
            self.wait_for(restored, f'Could not restore the reference at {joint}.', restore)
        print('PASS · original reference restored')

    def check(self):
        self.wait_for(self.ready, 'Start the simulator with controller:=true and check the ROS domain.')
        if self.car:
            self.check_car()
        else:
            self.check_joint()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('robot', choices=('fr3', 'ur5e', 'go1', 'diff_drive'))
    robot = parser.parse_args().robot
    # Keep the publisher alive during Ctrl+C so the finally block can send a stop.
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    node = RobotCheck(robot)
    try:
        node.check()
    except KeyboardInterrupt:
        return 130
    except (KeyError, RuntimeError) as error:
        print(f'FAIL · {robot} · {error}', file=sys.stderr)
        return 1
    finally:
        node.destroy_node()
        rclpy.shutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
