# 1.4 · Configure the ROS 2 Jazzy package source

You installed a compiler by asking Ubuntu for a package by name. How did Ubuntu know where to get it? **APT** searches a list of software sources called repositories. A Git repository holds files and their history. An APT repository supplies software packages that Ubuntu can install.

**ROS 2** is a collection of tools and libraries that let robot programs communicate. **Jazzy** is the release used here. In this lesson you will teach APT where to find it. Next lesson you will install it.

## 1 · Check the operating system

Open a new Ubuntu Bash terminal. For Docker, check that VS Code is connected to the course container. APT changes the Ubuntu environment where it runs.

Ubuntu describes itself in a text file called `/etc/os-release`. Read its settings into this shell. The command returns quietly.

```console
$ source /etc/os-release
(no output)
```

Two of those settings give the system name and the release nickname. Print them together.

```console
$ echo "$ID $VERSION_CODENAME"
ubuntu noble
```

Check which kind of processor the Ubuntu packages should target. `dpkg` is the tool Ubuntu uses to manage individual software packages.

```console
$ dpkg --print-architecture
amd64
```

Here `amd64` covers 64-bit Intel and AMD machines. `arm64` is also supported and is common inside Docker on Apple silicon. If the release or architecture differs, revisit [the platform choice](01-choose-a-platform.md).

Ubuntu also needs to handle text in UTF-8, an encoding that supports characters such as `θ` and `°`.

```console
$ locale charmap
UTF-8
```

**Only if the result differs**, set the text conventions for this shell to Ubuntu's built-in UTF-8 locale. Use a capital C.

```console
$ export LC_ALL=C.UTF-8
(no output)
```

Repeat the check. If new shells keep giving a different answer, follow the [Jazzy locale instructions](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html#set-locale) before continuing.

## 2 · Check the Ubuntu package sources

Refresh the local list. The output on your computer will be longer. Read any warnings about failed downloads before moving on.

```console
$ sudo apt update
…
Reading package lists... Done
…
```

Install the tools that handle secure downloads and Ubuntu software sources. Enter `y` if the proposed changes look right. If the tools are installed, APT may report that they are already at the newest version.

```console
$ sudo apt install ca-certificates curl software-properties-common
…
Do you want to continue? [Y/n]
```

Some development packages live in an Ubuntu collection called **Universe**. Enable it. If prompted, read the notice and press Enter to continue.

```console
$ sudo add-apt-repository universe
Adding component(s) 'universe' to all repositories.
…
```

Read the configured release groups. `grep` prints just the lines containing the word `Suites`.

```console
$ grep Suites /etc/apt/sources.list.d/ubuntu.sources
Suites: noble noble-updates noble-backports
Suites: noble-security
```

Look for all four names. If only `noble` appears, you may encounter conflicting versions in the next lesson. Use the [Jazzy development tools instructions](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html#install-development-tools-optional) to check the standard Ubuntu entry. Preserve the separate security entry. A custom image may use a different file layout.

## 3 · Download the ROS repository configuration

Return to the course folder in Ubuntu.

```console
$ cd ~/git/robotics-training
(no output)
```

Check that the download script is there.

```console
$ ls tools/get-ros-source.sh
tools/get-ros-source.sh
```

Open [get-ros-source.sh](../../tools/get-ros-source.sh) in VS Code. Find `base=`. It points at the ROS project's [official GitHub releases](https://github.com/ros-infrastructure/ros-apt-source/releases/latest). The script follows the current release, downloads the Ubuntu Noble file with `curl` and checks the package name and version. It runs as your ordinary user. Installation is a separate decision.

```console
$ bash tools/get-ros-source.sh
Downloading ros2-apt-source_1.3.0.noble_all.deb
Saved /home/ada/.cache/mrs-setup/ros2-apt-source.deb
```

The release number may change. `.deb` is Ubuntu's package file format. `.cache` is a hidden folder under your home directory. If you do not see the `Saved` line, stop here. Check the network, the [official release assets](https://github.com/ros-infrastructure/ros-apt-source/releases/latest) and the [ROS setup instructions](https://raw.githubusercontent.com/ros2/ros2_documentation/jazzy/source/Installation/_Apt-Repositories.rst). Avoid installing a leftover download from an earlier attempt.

Move to the folder where the script saved the file.

```console
$ cd ~/.cache/mrs-setup
(no output)
```

Ask `dpkg-deb` to read the package name from inside the download. The `-f` option requests a field from the package description.

```console
$ dpkg-deb -f ros2-apt-source.deb Package
ros2-apt-source
```

## 4 · Add the source and verify it

If the package name matches, install the configuration file and public signing key. Ubuntu uses the key to check the repository's signed package information. Here `-i` means **install**.

```console
$ sudo dpkg -i ros2-apt-source.deb
…
Setting up ros2-apt-source (1.3.0~noble) ...
```

**Predict** what the next refresh will read that the earlier one could not. Look for a line containing `packages.ros.org`. `Get` or `Hit` at the start depends on whether a download was needed.

```console
$ sudo apt update
…
Get:… http://packages.ros.org/ros2/ubuntu noble InRelease …
…
Reading package lists... Done
…
```

If an error mentions a signature or a failed download, stop and review the [official installation guide](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html). Leave package verification enabled.

Now ask APT which version it would choose for the full ROS desktop.

```console
$ apt-cache policy ros-jazzy-desktop-full
ros-jazzy-desktop-full:
  Installed: (none)
  Candidate: 0.11.0-…
  Version table:
     …
```

Read the two lines separately. `Installed: (none)` means it is absent on this machine, which is normal at this stage. **Candidate should have a version number**. The exact number will vary. A missing package or `Candidate: (none)` means APT needs attention before you continue.

**Try it yourself.** Ask for the candidate for `ros-dev-tools` by changing only the final word. Check which computer architecture you are using, then find the matching [amd64](https://repo.ros2.org/status_page/ros_jazzy_default.html) or [arm64](https://repo.ros2.org/status_page/ros_jazzy_unv8.html) status page. Once the packages are available, continue to [Lesson 1.5](05-install-ros.md).

---

[Module contents](README.md) · [Course overview](../../README.md)
