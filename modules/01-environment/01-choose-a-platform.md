# 1.1 · Choose a platform

The course runs on **Ubuntu 24.04 LTS (Noble)**. Choose one route below and finish with the same Ubuntu terminal check. A native installation gives the simulator direct access to your computer’s graphics hardware. Docker lets you keep your existing operating system and disk layout.

| Your computer | Start here | Where to keep the course folder |
|---|---|---|
| Windows PC with an Intel or AMD x64 processor | A for dual boot or D1 for Docker | Ubuntu home directory for A, a local Windows folder for D1 |
| Ubuntu 24.04 computer or a PC with a blank drive | B for native Ubuntu | Ubuntu home directory |
| Intel Mac | C for dual-boot considerations or D2 for Docker | Ubuntu home directory or a local macOS folder |
| Apple silicon Mac | D2 for Docker. Read C for native Linux limitations. | Local macOS folder |
| Other supported Linux distribution | D3 for Docker | Linux home directory |

Use a **Git clone** for the exercises. It includes the history and remote branches. A downloaded ZIP works for reading. Keep any edits in an extracted copy until you have transferred them to your personal branch in Lesson 1.2. Clone only once, on native Ubuntu or on your Docker host. Open the folder containing `README.md`, `modules/`, `examples/`, `robots/` and the hidden `.devcontainer/` directory.

## A · Keep Windows and install Ubuntu alongside it

Use this route on an x64 PC. In Windows, open **Settings → System → About** and read **System type**. An ARM-based PC needs a compatible route. The PC image below targets x86-64.

1. **Prepare a recovery path.** Back up important files to separate storage and check that you can open a file from the backup. Check device encryption or BitLocker and confirm you can retrieve the [Windows recovery key](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key). Keep it private. Confirm permission to repartition a managed computer.
2. **Check space.** Ubuntu documents at least 25 GB for the desktop. Allow additional space for ROS, build trees and recorded experiments. Leave room for Windows updates. Choose Docker if space or disk permissions are uncertain.
3. **Prepare the installer.** Download the [Ubuntu 24.04 desktop ISO](https://releases.ubuntu.com/24.04/) marked `desktop-amd64.iso` for either Intel or AMD x64. [Verify the image](https://ubuntu.com/tutorials/how-to-verify-ubuntu). Follow [Ubuntu’s USB instructions](https://ubuntu.com/desktop/docs/en/latest/how-to/create-a-bootable-usb-stick/) for Rufus on Windows. Use a spare USB drive of at least 8 GB. Writing the image erases the selected USB drive. Check its name and capacity first.
4. **Test the live session.** Restart, open the manufacturer’s one-time boot menu and select the UEFI USB entry. Choose **Try Ubuntu**. Test Wi-Fi, keyboard, trackpad and display. If you cannot use essential hardware, return to Windows and use D1.
5. **Inspect the proposed layout.** Open **Install Ubuntu**, choose the interactive setup and select **Install alongside** the existing Windows installation. Check which disk and partition the installer selected. Adjust the space allocation and verify that Windows and its recovery partitions will be preserved.
6. **Review before writing.** Follow the [Ubuntu Desktop installation guide](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/) to create a user and set the time zone. Read the final storage summary. Proceed only if it matches your plan. Remove the USB drive when prompted to restart.
7. **Test both systems.** Boot Ubuntu, then Windows, then Ubuntu again. Confirm your files are available in Windows. Continue with **Open the course on native Ubuntu** below.

**Stop before changing the disk** if Windows is missing, the installer offers only a whole-disk replacement, or you see an encryption or storage-controller warning. Review [dual boot](https://ubuntu.com/os/docs/latest/how-to/installation/dual-boot/), [BitLocker](https://ubuntu.com/desktop/docs/en/latest/reference/bitlocker-during-ubuntu-installation/) and [Intel RST](https://ubuntu.com/desktop/docs/en/latest/reference/intel-rst-during-ubuntu-installation/). A controller change can prevent Windows from booting. Docker remains available without changing those settings.

## B · Use Ubuntu as the only operating system

**Ubuntu already installed.** Run the following commands. If you see `Ubuntu 24.04` and `noble`, skip installation. For a different release, D3 lets you keep that release and work inside Noble.

```bash
. /etc/os-release
echo "$PRETTY_NAME / $VERSION_CODENAME"
dpkg --print-architecture
df -h "$HOME"
```

**New PC with an empty target drive.** Use the image, USB and live-session checks in A, steps 3 and 4. In the [desktop installer](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/), choose interactive setup. Identify the empty target by its model and capacity. Review the proposed layout, create your account and complete installation only if all changes are confined to that empty drive. If a disk contains an existing operating system or data, stop and use a preservation route. Remove the USB when prompted, boot from the internal drive and repeat the checks above.

### Open the course on native Ubuntu

Install [VS Code for Linux](https://code.visualstudio.com/docs/setup/linux) using the Ubuntu package matching your architecture. Use the terminal to install Git, create your repository directory and clone the course. Skip the clone command if you already have this checkout. Open the clone using **File → Open Folder** or `code .`.

```bash
sudo apt update
sudo apt install git
mkdir -p "$HOME/git"
cd "$HOME/git"
git clone https://github.com/mrs-metu/robotics-training.git
cd "$HOME/git/robotics-training"
code .
```

Skip the Docker instructions and go to **Check your Ubuntu terminal**.

## C · Decide whether native Linux fits your Mac

Open **Apple menu → About This Mac**. Apple identifies an Intel machine by **Processor** and an Apple silicon machine by **Chip**. See [Apple’s identification guide](https://support.apple.com/en-us/116943). Both types can use the matching Docker installer on a supported macOS release.

### Intel Mac

Dual boot depends on the exact model. [Boot Camp Assistant](https://support.apple.com/en-us/102622) is Apple’s Windows installer. For Ubuntu, follow this decision process.

1. Make a [Time Machine backup](https://support.apple.com/en-us/104984), check recovery access and identify whether the model has an [Apple T2 chip](https://support.apple.com/en-us/103265).
2. On a T2 Mac, [external boot restrictions](https://support.apple.com/en-us/102522) and model-specific drivers can affect installation. Review the [community T2 Ubuntu guide](https://wiki.t2linux.org/distributions/ubuntu/installation/) before considering native installation. For this course, choose D2 if installation would require changing security settings.
3. On a compatible older Intel Mac, use [Ubuntu’s macOS USB instructions](https://ubuntu.com/desktop/docs/en/latest/how-to/create-a-bootable-usb-stick/) with the amd64 image. Hold [Option at startup](https://support.apple.com/en-us/102603) to select the USB drive. In **Try Ubuntu**, test the keyboard, trackpad, Wi-Fi, display and storage detection.
4. Proceed only with a model-specific installation plan and a clearly identified Linux target. Preserve macOS, its APFS container, recovery data and the existing EFI system partition. If you cannot identify the intended space, exit the installer and use D2. After a native installation, test both startup choices, then follow **Open the course on native Ubuntu**.

### Apple silicon Mac

Use **D2** for this course. An Apple silicon Mac has a different boot process and hardware support requirements. The PC amd64 USB procedure does not apply. Native Linux options exist for some models. Check the [Asahi feature matrix](https://asahilinux.org/docs/platform/feature-support/overview/) for your exact chip and the [Ubuntu Asahi community support policy](https://ubuntuasahi.org/support/) for supported releases. A model with Linux support may still lack the Ubuntu 24.04 environment used here.

## D · Run Ubuntu inside Docker

Complete **one** host setup, then follow **Open the shared development container**. These initial commands run on your current operating system. Later course commands run inside Ubuntu.

Install [Git for your host](https://git-scm.com/install/). Open PowerShell on Windows or a host terminal on macOS or Linux. Keep your repository under your home directory. For an existing checkout, skip the clone. The per-repository line-ending setting below keeps Ubuntu scripts in Linux format on Windows.

**Windows PowerShell**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/git"
Set-Location "$HOME/git"
git clone --config core.autocrlf=input https://github.com/mrs-metu/robotics-training.git
```

**macOS or Linux**

```bash
mkdir -p "$HOME/git"
cd "$HOME/git"
git clone https://github.com/mrs-metu/robotics-training.git
```

Open `git/robotics-training` under your home directory in VS Code after installing Docker. Keep the Git metadata in this mounted folder.

### D1 · Windows with WSL 2

1. Check [Docker Desktop’s Windows requirements](https://docs.docker.com/desktop/setup/install/windows-install/), including hardware virtualization. In PowerShell, run `wsl --version` and `wsl --status`.
2. If WSL is absent, open PowerShell as Administrator and follow [Microsoft’s WSL installation guide](https://learn.microsoft.com/en-us/windows/wsl/install). Use `wsl --install --no-distribution` for Docker alone and restart if prompted. Run `wsl --update`, then repeat the version check. Docker Desktop can run from Windows without a separate Ubuntu distribution.
3. Install Docker Desktop, select the [WSL 2 backend](https://docs.docker.com/desktop/features/wsl/) and use Linux containers. Start Docker Desktop. Open your Windows copy of the repository in [VS Code for Windows](https://code.visualstudio.com/docs/setup/windows).

### D2 · macOS with Intel or Apple silicon

1. Check the macOS version and chip in **About This Mac**. On the [Docker Desktop for Mac page](https://docs.docker.com/desktop/setup/install/mac-install/), select **Mac with Intel chip** for Intel or **Mac with Apple silicon** for an Apple chip.
2. Open the downloaded disk image, move Docker to Applications and start it. Complete first-run setup and wait for the engine. Install [VS Code for macOS](https://code.visualstudio.com/download) and open the local course folder.
3. Keep the default architecture selection. In the Ubuntu terminal, expect `amd64` on Intel and `arm64` on Apple silicon. ROS 2 Jazzy provides Noble packages for both. Check the package candidates in Lessons 1.4–1.5 and the MuJoCo installation in Lesson 1.6.

### D3 · Linux

1. Follow [Docker Engine for Ubuntu](https://docs.docker.com/engine/install/ubuntu/) or select your distribution from [Docker’s Linux installation list](https://docs.docker.com/engine/install/). Choose the repository instructions matching the host distribution. Start the engine as described there.
2. Verify that the same user running [VS Code for Linux](https://code.visualstudio.com/docs/setup/linux) can access the engine. If access fails, review [rootless mode](https://docs.docker.com/engine/security/rootless/) and [Linux post-installation options](https://docs.docker.com/engine/install/linux-postinstall/). Membership in the Docker group confers root-level privileges. Use the access method approved for your machine.

### Open the shared development container

Run these commands from PowerShell on Windows or a host terminal on macOS or Linux.

```text
docker version
docker run --rm hello-world
docker run --rm mcr.microsoft.com/devcontainers/base:ubuntu-24.04 dpkg --print-architecture
```

Look for a Docker client and server, a successful greeting and the expected architecture. If only the client responds, check that Docker is running and your account can reach it.

1. Install Microsoft’s [Dev Containers extension](https://code.visualstudio.com/docs/devcontainers/containers) in VS Code. Review the supplied [development container configuration](../../.devcontainer/devcontainer.json). It requests Ubuntu 24.04, the `vscode` user, Desktop Lite, software rendering and the C++, CMake, Python and debugger extensions. Its setup command links the mounted checkout to `~/git/robotics-training` inside Ubuntu.
2. With the repository root open, press **F1** and select **Dev Containers: Reopen in Container**. Wait for the build and open a new terminal. Keep all ROS terminals in this same container.
3. In **Ports**, open the local address forwarded for container port **6080**. In [Desktop Lite](https://github.com/devcontainers/features/blob/main/src/desktop-lite/README.md), select **Connect** and enter the default password `vscode`. Keep this address private and local to your computer. Graphical Linux tools appear on this desktop.
4. Check `whoami`, `echo "$DISPLAY"` and `echo "$LIBGL_ALWAYS_SOFTWARE"`. Expect `vscode`, a nonempty display and `1`. Software rendering can be slow. Lesson 1.6 checks MuJoCo without opening a viewer.

Keep source files and data in the [mounted project folder](https://docs.docker.com/engine/storage/bind-mounts/). Rebuilding the container can remove packages installed interactively. Repeat the package setup in Lessons 1.2–1.5 as needed and rerun Lesson 1.6.

## Check your Ubuntu terminal

In a VS Code terminal at the course root, run the following inside Ubuntu.

```bash
pwd
ls -a
. /etc/os-release
echo "$PRETTY_NAME / $VERSION_CODENAME"
dpkg --print-architecture
test -f README.md && test -d modules && test -d examples && test -w . && echo "Course folder ready"
```

Expect Ubuntu 24.04, `noble`, `amd64` or `arm64`, and `Course folder ready`. In Docker, create a note in the ignored `practice/` directory inside the mounted folder and confirm that the same note is visible on the host. Explain which files survive a restart and which packages might need reinstalling after a rebuild. Continue with [Lesson 1.2](02-terminal-and-git.md).

---

[Module contents](README.md) · [Course overview](../../README.md)
