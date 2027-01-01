#!/usr/bin/env bash
# Link this checkout into a separate colcon workspace. No recursive copying.
set -euo pipefail
if (( $# > 1 )); then
    echo "Usage: bash link_workspace.sh [workspace]" >&2
    exit 2
fi
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd -P)
src="${1:-$HOME/ros_ws}/src"
packages=(
    examples/ros2_ws/src/mrs_source
    examples/ros2_ws/src/mrs_reader
    robots/mrs_models
    robots/mrs_sim
    robots/mrs_control
)
# Validate every package and name before writing any links.
for package in "${packages[@]}"; do
    target="$repo/$package"
    dest="$src/${package##*/}"
    if [[ ! -f "$target/package.xml" ]]; then
        echo "Missing $target/package.xml. Check the selected branch." >&2
        exit 1
    fi
    if [[ -e "$dest" || -L "$dest" ]]; then
        if [[ ! -L "$dest" || ! "$dest" -ef "$target" ]]; then
            echo "Existing path differs: $dest. Inspect it or choose another workspace." >&2
            exit 1
        fi
    fi
done

mkdir -p -- "$src"
for package in "${packages[@]}"; do
    dest="$src/${package##*/}"
    if [[ ! -L "$dest" ]]; then
        ln -srT -- "$repo/$package" "$dest"
    fi
    printf '%s -> %s\n' "$dest" "$(readlink -- "$dest")"
done
