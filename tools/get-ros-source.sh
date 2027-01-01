#!/usr/bin/env bash
# Download the official ROS 2 repository configuration. Installation is a separate step.
set -eu
source /etc/os-release
if [[ "$ID" != ubuntu || "$VERSION_CODENAME" != noble ]]; then
    echo "This course uses Ubuntu 24.04 (Noble). Check your terminal." >&2
    exit 1
fi

base=https://github.com/ros-infrastructure/ros-apt-source/releases
latest=$(curl --proto '=https' -fsSL -o /dev/null -w '%{url_effective}' "$base/latest")
version=${latest##*/}
if [[ "$latest" != "$base/tag/$version" || ! "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    echo "Check the latest ROS release at $base/latest" >&2
    exit 1
fi

# Keep a partial download separate from the file the student will inspect.
folder="$HOME/.cache/mrs-setup"
mkdir -p "$folder"
temp=$(mktemp "$folder/download.XXXXXXXX")
trap 'rm -f -- "$temp"' EXIT
file="ros2-apt-source_${version}.noble_all.deb"
echo "Downloading $file"
curl --proto '=https' -fsSL "$base/download/$version/$file" -o "$temp"
if [[ "$(dpkg-deb -f "$temp" Package)" != ros2-apt-source ||
      "$(dpkg-deb -f "$temp" Version)" != "$version~noble" ]]; then
    echo "Unexpected package or version. Stop here and inspect the release." >&2
    exit 1
fi
mv -T -- "$temp" "$folder/ros2-apt-source.deb"
echo "Saved $folder/ros2-apt-source.deb"
