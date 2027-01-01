# 1.7 · Environment references

Pick a question, find its answer in the linked manual, then verify it in a new shell.

## Choose a native Ubuntu installation

- [Ubuntu 24.04 images](https://releases.ubuntu.com/24.04/), [download verification](https://ubuntu.com/tutorials/how-to-verify-ubuntu) and [bootable USB guide](https://ubuntu.com/desktop/docs/en/latest/how-to/create-a-bootable-usb-stick/) — Identify the desktop ISO for an x64 PC, the checksum for that file and the device that would receive the image.
- [Ubuntu Desktop installation](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/) — Find the live session, installation choices and final storage summary. How does your choice differ between a blank computer and one that already has Windows?
- [Dual boot with Windows](https://ubuntu.com/os/docs/latest/how-to/installation/dual-boot/), [BitLocker](https://ubuntu.com/desktop/docs/en/latest/reference/bitlocker-during-ubuntu-installation/) and [Intel RST](https://ubuntu.com/desktop/docs/en/latest/reference/intel-rst-during-ubuntu-installation/) — Identify two reasons to stop before making disk changes. Find [Microsoft’s recovery key guidance](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key) without sharing the key.

## Check Mac compatibility

- [Identify your Mac processor](https://support.apple.com/en-us/116943), [identify T2 models](https://support.apple.com/en-us/103265) and [Time Machine](https://support.apple.com/en-us/104984) — Find the chip, exact model and date of your latest backup.
- [Intel startup keys](https://support.apple.com/en-us/102603), [T2 startup security](https://support.apple.com/en-us/102522) and [community Ubuntu instructions for T2](https://wiki.t2linux.org/distributions/ubuntu/installation/) — Which restrictions could prevent an Intel Mac from starting a live USB? Which devices would you test first?
- [Asahi Linux hardware support](https://asahilinux.org/docs/platform/feature-support/overview/) and [Ubuntu Asahi release policy](https://ubuntuasahi.org/support/) — Check hardware and operating system support separately. Explain why the course uses Docker on Apple silicon.

## Run Docker on your host

- [Windows installation](https://docs.docker.com/desktop/setup/install/windows-install/), [WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands) and [Docker’s WSL 2 backend](https://docs.docker.com/desktop/features/wsl/) — Check the WSL version and explain where the course’s Ubuntu filesystem comes from.
- [Docker Desktop on Mac](https://docs.docker.com/desktop/setup/install/mac-install/) — Match the installer to your chip. Predict the architecture reported inside Ubuntu and test it.
- [Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/), [other Linux distributions](https://docs.docker.com/engine/install/), [Linux permissions](https://docs.docker.com/engine/install/linux-postinstall/) and [rootless mode](https://docs.docker.com/engine/security/rootless/) — Which host user can run the Docker client? What privileges does that user have?
- [VS Code Dev Containers](https://code.visualstudio.com/docs/devcontainers/containers), [Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) and [Desktop Lite](https://github.com/devcontainers/features/blob/main/src/desktop-lite/README.md) — Locate the shared project folder and the local address of the graphical desktop. What survives a rebuild?

## Learn the shell and editor

- [Ubuntu command line](https://ubuntu.com/tutorials/command-line-for-beginners) and [VS Code terminal basics](https://code.visualstudio.com/docs/terminal/basics) — Set different working directories in two split terminals.
- [Pro Git, chapters 2 and 3](https://git-scm.com/book/en/v2) — Use a single file to demonstrate the difference between a working copy, the index and a commit.
- [Git branch switching](https://git-scm.com/docs/git-switch), [worktrees](https://git-scm.com/docs/git-worktree) and [Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet) — Compare an exercise with a solution and explain how to review an agent's edits.
- [VS Code for Linux](https://code.visualstudio.com/docs/setup/linux), [GCC debugging](https://code.visualstudio.com/docs/cpp/config-linux) and [Python environments](https://code.visualstudio.com/docs/python/environments) — Find the binary or interpreter that your debugger uses.
- [Python 3.12 virtual environments](https://docs.python.org/3.12/library/venv.html) — Compare `PATH` before and after activation.

## Verify your ROS installation

- [Jazzy installation with Ubuntu debs](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html), [official source text](https://raw.githubusercontent.com/ros2/ros2_documentation/jazzy/source/Installation/Ubuntu-Install-Debs.rst) and [ROS apt sources](https://github.com/ros-infrastructure/ros-apt-source/releases/latest) — Find the repository, desktop installation and development tools.
- [Robot State Publisher](https://index.ros.org/p/robot_state_publisher/#jazzy) and [TF messages](https://index.ros.org/p/tf2_msgs/#jazzy) — What does a joint state describe? What does its corresponding transform describe?

---

[Module contents](README.md) · [Course overview](../../README.md)
