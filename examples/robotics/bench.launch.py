"""Start the installed MuJoCo demo and the adjacent simulation tracker."""

from pathlib import Path

from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    demos = get_package_share_path("mujoco_ros2_control_demos")
    scene = demos / "launch" / "01_basic_robot.launch.py"
    tracker = Path(__file__).resolve().with_name("track.py")
    return LaunchDescription([
        DeclareLaunchArgument("headless", default_value="false"),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(scene)),
            launch_arguments={"headless": LaunchConfiguration("headless")}.items(),
        ),
        ExecuteProcess(cmd=["/usr/bin/python3", str(tracker)], output="screen"),
    ])
