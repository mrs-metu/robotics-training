# 1.4 · Configure the ROS 2 Jazzy package source

Use the Ubuntu terminal where you will build and run the examples. If you chose Docker, run every command **inside the same development container**. This lesson follows the [official Jazzy Ubuntu installation guide](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) and its [repository setup instructions](https://raw.githubusercontent.com/ros2/ros2_documentation/jazzy/source/Installation/_Apt-Repositories.rst).

## Check the operating system

```bash
. /etc/os-release
echo "$ID $VERSION_CODENAME"
dpkg --print-architecture
locale charmap
```

Expect `ubuntu noble` (24.04), `amd64` or `arm64`, and `UTF-8`. If the release or architecture differs, revisit [Lesson 1.1](01-choose-a-platform.md). If the locale is missing, run `sudo locale-gen en_US.UTF-8`, then `export LANG=en_US.UTF-8` and repeat `locale charmap`.

## Enable the Ubuntu repositories

```bash
sudo apt update
sudo apt install ca-certificates curl software-properties-common
sudo add-apt-repository -y universe
grep -E '^(Suites|Components):' /etc/apt/sources.list.d/ubuntu.sources
```

Look for `universe` and the suites `noble`, `noble-updates` and `noble-backports`. Missing update suites can prevent the development tools from installing. For a standard Ubuntu 24.04 installation, follow the [development tools section](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html#install-development-tools-optional) to correct the main Ubuntu entry if necessary. Preserve the separate `noble-security` entry. On a custom image, check the equivalent entries under `/etc/apt/sources.list*` first.

## Add the official ROS 2 repository

The [ros2-apt-source package](https://github.com/ros-infrastructure/ros-apt-source/releases/latest) supplies the repository configuration and public signing key. The block below selects the current Noble release. It runs in a subshell so a failed download stops the setup and leaves your terminal open.

```bash
(
  set -eu
  base=https://github.com/ros-infrastructure/ros-apt-source/releases
  latest=$(curl -fsSL -o /dev/null -w '%{url_effective}' "$base/latest")
  version=${latest##*/}
  folder=$(mktemp -d)
  file="$folder/ros2-apt-source.deb"
  curl -fsSL "$base/download/$version/ros2-apt-source_${version}.noble_all.deb" -o "$file"
  test "$(dpkg-deb -f "$file" Package)" = ros2-apt-source
  sudo dpkg -i "$file"
  sudo apt update
)
```

If GitHub redirects fail, download the file named `ros2-apt-source_<version>.noble_all.deb` from the [official release assets](https://github.com/ros-infrastructure/ros-apt-source/releases/latest). Use `sudo dpkg -i` with that file's exact path inside Ubuntu, then run `sudo apt update`. Resolve any signature or repository error before continuing.

## Confirm that APT sees Jazzy

```bash
apt-cache policy ros-jazzy-desktop-full ros-dev-tools python3-rosdep \
  ros-jazzy-robot-state-publisher ros-jazzy-tf2-msgs
```

Each name should have a candidate version. If a package is absent or shows `(none)`, check the release, the Ubuntu suites and the last `apt update` output. Compare the ROS packages with the official Noble build status for [amd64](https://repo.ros2.org/status_page/ros_jazzy_default.html) or [arm64](https://repo.ros2.org/status_page/ros_jazzy_unv8.html). Continue to [Lesson 1.5](05-install-ros.md) once the package lists are current.

---

[Module contents](README.md) · [Course overview](../../README.md)
