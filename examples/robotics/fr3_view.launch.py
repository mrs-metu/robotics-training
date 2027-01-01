"""Show the FR3 at the course home pose. The sliders publish joint states only."""

from pathlib import Path

import yaml
from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    robots = Path(__file__).resolve().parents[2] / 'robots'
    models = robots / 'mrs_models'
    # This first viewer runs directly from a checkout, before colcon installs mrs_models.
    # The simulation launch uses the original package:// paths in the installed URDF.
    description = (models / 'fr3.urdf').read_text().replace(
        'package://mrs_models/', models.as_uri() + '/')
    settings = yaml.safe_load((models / 'fr3.yaml').read_text())
    home = dict(zip(settings['joints'], settings['home'], strict=True))

    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': ParameterValue(description, value_type=str)}]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui',
             parameters=[{'zeros': home}]),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', str(robots / 'mrs_sim' / 'view.rviz'), '-f', 'base_link']),
    ])
