"""One device, optional independent controller and two optional views."""

from pathlib import Path

import yaml
from ament_index_python.packages import get_package_share_directory as share
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction, Shutdown
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration as Arg
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def configure(context):
    robot = Arg('robot').perform(context)
    folder = Path(share('mrs_models'))
    config = yaml.safe_load((folder / f'{robot}.yaml').read_text())
    wheels = robot == 'diff_drive'
    if config['mode'] != ('velocity' if wheels else 'position'):
        raise ValueError('Mode does not match the physical actuators')
    cache = Path(Arg('cache').perform(context)).expanduser()
    scene = folder / 'diff_drive.xml' if wheels else cache / robot / 'scene.xml'
    if not scene.is_file():
        raise FileNotFoundError(f'{scene} missing. Run python3 robots/mrs_models/fetch_models.py {robot}')
    common = {k: config[k] for k in ('mode', 'joints')}
    motors = dict(common, scene=str(scene), actuator_names=config['actuator_names'],
                  frame='trunk' if robot == 'go1' else 'base_link',
                  body={'go1': 'trunk', 'diff_drive': 'base_link'}.get(robot, 'world'),
                  viewer=ParameterValue(Arg('viewer'), value_type=bool))
    if not wheels:
        motors['keyframe'] = config['keyframe']
    inputs = ('lower', 'upper') + (('track', 'wheel_radius') if wheels else ('home', 'speed'))
    control = dict(common, **{k: config[k] for k in inputs})
    description = (folder / f'{robot}.urdf').read_text()
    return [
        Node(package='mrs_sim', executable='simulator', namespace=robot,
             parameters=[motors], output='screen', on_exit=Shutdown()),
        Node(package='mrs_control', executable='controller', namespace=robot,
             parameters=[control], output='screen', condition=IfCondition(Arg('controller'))),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             namespace=robot, parameters=[{'robot_description': ParameterValue(description, value_type=str)}]),
        Node(package='rviz2', executable='rviz2', namespace=robot,
             arguments=['-d', str(Path(share('mrs_sim')) / 'view.rviz')],
             condition=IfCondition(Arg('rviz'))),
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('robot', default_value='diff_drive',
                              choices=['fr3', 'ur5e', 'go1', 'diff_drive']),
        DeclareLaunchArgument('cache', default_value=str(Path.home() / '.cache/mrs_models')),
        DeclareLaunchArgument('controller', default_value='false'),
        DeclareLaunchArgument('viewer', default_value='false'),
        DeclareLaunchArgument('rviz', default_value='false'),
        OpaqueFunction(function=configure),
    ])
