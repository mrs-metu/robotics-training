#!/usr/bin/env bash
# Read this list before installing. Run the script with Bash as your normal user.
set -eu

packages=(
    # Desktop Full, the build system, ROS clients and launch tools
    ros-jazzy-desktop-full
    ros-dev-tools
    python3-colcon-common-extensions
    python3-rosdep
    ros-jazzy-ament-cmake
    ros-jazzy-rclcpp
    ros-jazzy-rclpy
    ros-jazzy-launch-ros
    ros-jazzy-ros2launch
    ros-jazzy-ament-index-python

    # Talker and listener, common messages and rosbag file formats
    ros-jazzy-demo-nodes-cpp
    ros-jazzy-demo-nodes-py
    ros-jazzy-turtlesim
    ros-jazzy-std-msgs
    ros-jazzy-std-srvs
    ros-jazzy-sensor-msgs
    ros-jazzy-geometry-msgs
    ros-jazzy-rosbag2
    ros-jazzy-rosbag2-storage-mcap
    ros-jazzy-rosbag2-storage-sqlite3

    # rqt, Qt Designer and graphing
    ros-jazzy-rqt
    ros-jazzy-rqt-common-plugins
    ros-jazzy-rqt-graph
    ros-jazzy-rqt-plot
    ros-jazzy-rqt-image-view
    ros-jazzy-rqt-gui-py
    ros-jazzy-qt-gui
    ros-jazzy-python-qt-binding
    python3-pyqt5
    python3-pyqt5.qtsvg
    python3-pyqtgraph
    qttools5-dev-tools
    pyqt5-dev-tools

    # Camera, image transport and OpenCV
    ros-jazzy-usb-cam
    ros-jazzy-image-tools
    ros-jazzy-image-view
    ros-jazzy-cv-bridge
    ros-jazzy-image-transport
    ros-jazzy-image-transport-plugins
    ros-jazzy-compressed-image-transport
    python3-opencv
    libopencv-dev
    v4l-utils

    # RViz, robot descriptions, coordinate frames and simulation support
    ros-jazzy-rviz2
    ros-jazzy-joint-state-publisher-gui
    ros-jazzy-robot-state-publisher
    ros-jazzy-urdf-tutorial
    ros-jazzy-xacro
    ros-jazzy-tf2-tools
    ros-jazzy-tf2-ros
    ros-jazzy-tf2-msgs
    libglfw3-dev
    python3-yaml
)

# Each element of the list becomes one package name for APT.
case "${1:-}" in
    preview)
        echo "Checking ${#packages[@]} package names. No changes will be made."
        apt-get --simulate install "${packages[@]}"
        ;;
    install)
        echo "Requesting ${#packages[@]} packages from APT."
        sudo apt install "${packages[@]}"
        ;;
    *)
        echo 'Usage: bash tools/ros-packages.sh preview | install' >&2
        exit 2
        ;;
esac
