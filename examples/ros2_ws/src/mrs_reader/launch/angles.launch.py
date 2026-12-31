"""Launch the encoder and load the reader settings from its installed package."""

from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = get_package_share_path('mrs_reader') / 'config' / 'reader.yaml'
    return LaunchDescription([
        Node(package='mrs_source', executable='angle_source'),
        Node(
            package='mrs_reader',
            executable='reader',
            parameters=[str(config)],
            output='screen',
        ),
    ])
