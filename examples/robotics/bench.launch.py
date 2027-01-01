"""Small example of composing the installed launch file for a specific lab."""
from pathlib import Path
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    entry = Path(get_package_share_directory('mrs_sim')) / 'robot.launch.py'
    return LaunchDescription([IncludeLaunchDescription(
        PythonLaunchDescriptionSource(str(entry)),
        launch_arguments={'robot': 'fr3', 'controller': 'true'}.items(),
    )])
