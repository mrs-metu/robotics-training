#!/usr/bin/env bash
# Run in a fresh Bash shell after lesson 1.6. This never downloads robot assets.
set -eo pipefail
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
ws=${1:-"$HOME/ros_ws"}
if [[ -n "${VIRTUAL_ENV:-}" ]]; then
    echo 'Deactivate the virtual environment before building ROS packages.' >&2
    exit 1
fi
if [[ -z "${ROS_DISTRO:-}" ]]; then source /opt/ros/jazzy/setup.bash; fi
if [[ "$ROS_DISTRO" != jazzy ]]; then echo 'Use a clean ROS 2 Jazzy shell.' >&2; exit 1; fi
if [[ -z "${MUJOCO_ROOT:-}" ]]; then
    MUJOCO_ROOT=$("$repo/.venv/bin/python" -c 'from importlib.util import find_spec
from pathlib import Path
print(Path(find_spec("mujoco").origin).parent)')
fi
bash "$repo/tools/git/link_workspace.sh" "$ws"
cd "$ws"
export MUJOCO_ROOT
colcon build --symlink-install --packages-select mrs_source mrs_reader mrs_models mrs_control mrs_sim
printf 'Source this in every ROS terminal after the Jazzy underlay: %s/install/local_setup.bash\n' "$PWD"
