#!/usr/bin/env python3
"""Probe only the isolated diff_drive simulation started with controller:=false."""

import argparse
import math
import os
from pathlib import Path
import sys
from time import monotonic

import rclpy
from rclpy.duration import Duration
from rclpy.node import Node
from rclpy.parameter_client import AsyncParameterClient
from sensor_msgs.msg import JointState
from std_msgs.msg import Bool


NS = '/diff_drive'
SIM = NS + '/simulator'
WHEELS = ['left_wheel_joint', 'right_wheel_joint']
STOPPED = 0.05  # measured rad/s, including small contact effects


def invalid_commands():
    yield 'missing wheel', JointState(name=WHEELS[:1], velocity=[2.0])
    yield 'missing value', JointState(name=WHEELS, velocity=[2.0])
    yield 'duplicate wheel', JointState(name=[WHEELS[0]] * 2, velocity=[2.0, -2.0])
    for value in (math.nan, math.inf, 13.0, -13.0):
        yield f'invalid speed {value}', JointState(name=WHEELS, velocity=[2.0, value])
    yield 'position only', JointState(name=WHEELS, position=[2.0, 2.0])
    yield 'mixed modes', JointState(name=WHEELS, velocity=[2.0, 2.0], position=[0.0, 0.0])
    yield 'effort supplied', JointState(name=WHEELS, velocity=[2.0, 2.0], effort=[0.0, 0.0])


class PortCheck(Node):
    def __init__(self):
        super().__init__('check_ports', namespace=NS, use_global_arguments=False)
        self.writer = None
        self.fresh = self.angle = self.speed = None
        self.reports = self.samples = 0
        self.create_subscription(Bool, 'command_fresh', self.status, 10)
        self.create_subscription(JointState, 'joint_states', self.state, 10)

    def status(self, msg):
        self.fresh = msg.data
        self.reports += 1

    def state(self, msg):
        if (sorted(msg.name) != WHEELS or len(msg.position) != 2 or len(msg.velocity) != 2
                or not all(map(math.isfinite, [*msg.position, *msg.velocity]))):
            raise RuntimeError('Expected two finite wheel angles and speeds.')
        self.angle = [msg.position[msg.name.index(w)] for w in WHEELS]
        self.speed = [msg.velocity[msg.name.index(w)] for w in WHEELS]
        self.samples += 1

    def isolated(self):
        # Check graph ownership before creating a writer and again before each packet.
        nodes = self.get_node_names_and_namespaces()
        if any(name == 'controller' for name, namespace in nodes):
            raise RuntimeError('Controller detected. Start diff_drive with controller:=false.')
        expected = [self.get_fully_qualified_name()] if self.writer else []

        def owners(endpoints):
            return [f'{p.node_namespace.rstrip("/")}/{p.node_name}' for p in endpoints]

        if owners(self.get_publishers_info_by_topic('command')) != expected:
            raise RuntimeError('Unexpected command publisher. Use an isolated simulation domain.')
        if (nodes.count(('simulator', NS)) != 1
                or owners(self.get_subscriptions_info_by_topic('command')) != [SIM]
                or owners(self.get_publishers_info_by_topic('joint_states')) != [SIM]
                or owners(self.get_publishers_info_by_topic('command_fresh')) != [SIM]):
            raise RuntimeError('Expected one simulator as sole command receiver and state source.')

    def wait(self, condition, timeout, error):
        deadline = monotonic() + timeout
        while monotonic() < deadline:
            rclpy.spin_once(self, timeout_sec=0.01)
            if self.writer:
                self.isolated()
            if condition():
                return
        raise RuntimeError(error)

    def prepare(self):
        parameters = AsyncParameterClient(self, SIM)
        self.wait(lambda: parameters.services_are_ready() and self.samples >= 10 and self.reports >= 10,
                  7, 'Start the diff_drive simulator on this ROS domain.')
        self.isolated()
        response = parameters.get_parameters(['scene', 'mode'])
        self.wait(response.done, 3, 'Simulator parameters unavailable.')
        scene, mode = response.result().values
        if Path(scene.string_value).name != 'diff_drive.xml' or mode.string_value != 'velocity':
            raise RuntimeError('Expected the diff_drive MuJoCo scene in velocity mode.')
        self.isolated()
        self.writer = self.create_publisher(JointState, 'command', 1)
        self.wait(lambda: self.writer.get_subscription_count() == 1, 3, 'Command port unavailable.')
        self.observe_idle('preflight', 0.5)

    def send(self, message):
        self.isolated()
        if self.writer.get_subscription_count() != 1:
            raise RuntimeError('Lost exclusive simulator connection.')
        sent = monotonic()
        self.writer.publish(message)
        if not self.writer.wait_for_all_acked(Duration(seconds=0.1)):
            raise RuntimeError('No transport acknowledgement from simulator.')
        return sent

    def observe_idle(self, label, seconds):
        start = monotonic()
        samples, reports = self.samples, self.reports

        def idle():
            if self.fresh or max(map(abs, self.speed)) > STOPPED:
                raise RuntimeError(f'{label} unexpectedly active, wheel speeds {self.speed}')
            return (monotonic() - start >= seconds and self.samples >= samples + 5
                    and self.reports >= reports + 5)

        self.wait(idle, seconds + 1, f'{label} missing state or freshness updates.')

    def check(self):
        self.prepare()
        for label, command in invalid_commands():
            self.send(command)
            self.observe_idle(label, 0.15)
            print(f'PASS · rejected {label}')

        # Send once. The right wheel must move forward and the left in reverse.
        start = self.angle
        sent = self.send(JointState(name=WHEELS[::-1], velocity=[3.0, -3.0]))
        self.wait(lambda: self.fresh, 0.2, 'No valid-command acknowledgement.')

        def turning():
            return (self.fresh and self.speed[0] < -0.5 and self.speed[1] > 0.5
                    and self.angle[0] < start[0] - 0.04 and self.angle[1] > start[1] + 0.04)

        self.wait(turning, 0.25, 'Incorrect signs for reversed wheel order.')
        print(f'PASS · reordered names, left/right speeds {self.speed[0]:.2f}, {self.speed[1]:.2f} rad/s')

        self.wait(lambda: not self.fresh, 0.4, 'Watchdog did not expire.')
        elapsed = monotonic() - sent
        # Allow for 100 Hz status sampling, DDS transit and local scheduling.
        if not 0.23 <= elapsed <= 0.35:
            raise RuntimeError(f'Expected a 250 ms timeout, observed {elapsed * 1000:.0f} ms.')
        print(f'PASS · command expired after {elapsed * 1000:.0f} ms')
        self.wait(lambda: max(map(abs, self.speed)) <= STOPPED, 2, 'Wheels did not stop.')
        self.observe_idle('watchdog', 0.15)
        print(f'PASS · both measured speeds stayed within ±{STOPPED} rad/s of zero')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    domain = os.getenv('ROS_DOMAIN_ID', '')
    if (os.getenv('ROS_AUTOMATIC_DISCOVERY_RANGE') != 'LOCALHOST' or os.getenv('ROS_STATIC_PEERS')
            or not domain.isdecimal() or int(domain) == 0):
        parser.error('Use LOCALHOST discovery without static peers and a nonzero simulation-only ROS_DOMAIN_ID.')
    rclpy.init(args=[])
    node = PortCheck()
    try:
        node.check()
    except RuntimeError as error:
        print(f'FAIL · {error}', file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
    return 0


if __name__ == '__main__':
    sys.exit(main())
