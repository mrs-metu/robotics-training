# 1.1 · Choose where you will run Ubuntu

You can start with a computer, an internet connection and this page. You will learn to use a terminal before downloading any course files. No programming, Git account or robot is required.

**Ubuntu** is an operating system, like Windows or macOS. Most of the course uses Ubuntu 24.04 LTS. Its release name is Noble. Our robotics software is packaged for that version.

## Choose one route

| What you have | What to do today |
|---|---|
| Ubuntu 24.04 already installed | Open **Settings → System → About** and check the OS name. Go straight to **Open your first terminal** below. |
| A Windows PC where you want to choose Windows or Ubuntu at startup | Read A for dual boot. This changes the disk layout. |
| A PC with an empty drive for Ubuntu | Read B. |
| A Mac where you are considering a native installation | Read C. |
| Windows, macOS or Linux and you want to keep your current setup | Read D. You can do the first exercises in a window on your existing system. |

A **native installation** runs directly on the computer. **Dual boot** means you choose one of two installed systems each time you start the machine. **Docker** runs the Ubuntu environment in a container, a separate working environment that can share a folder with your computer. If you are uncertain about changing a disk, choose D.

## A · Keep Windows and install Ubuntu alongside it

Use this route on an x64 PC. In Windows, open **Settings → System → About** and read **System type**. An ARM-based PC needs a compatible route. The PC image below targets x86-64.

1. **Prepare a recovery path.** Back up important files to separate storage and check that you can open a file from the backup. Check device encryption or BitLocker and confirm you can retrieve the [Windows recovery key](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key). Keep it private. Confirm permission to repartition a managed computer.
2. **Check space.** Ubuntu documents at least 25 GB for the desktop. Allow additional space for ROS, build trees and recorded experiments. Leave room for Windows updates. Choose Docker if space or disk permissions are uncertain.
3. **Prepare the installer.** Download the [Ubuntu 24.04 desktop ISO](https://releases.ubuntu.com/24.04/) marked `desktop-amd64.iso` for either Intel or AMD x64. [Verify the image](https://ubuntu.com/tutorials/how-to-verify-ubuntu). Follow [Ubuntu’s USB instructions](https://ubuntu.com/desktop/docs/en/latest/how-to/create-a-bootable-usb-stick/) for Rufus on Windows. Use a spare USB drive of at least 8 GB. Writing the image erases the selected USB drive. Check its name and capacity first.
4. **Test the live session.** Restart, open the manufacturer’s one-time boot menu and select the UEFI USB entry. Choose **Try Ubuntu**. Test Wi-Fi, keyboard, trackpad and display. If you cannot use essential hardware, return to Windows and use D.
5. **Inspect the proposed layout.** Open **Install Ubuntu**, choose the interactive setup and select **Install alongside** the existing Windows installation. Check which disk and partition the installer selected. Adjust the space allocation and verify that Windows and its recovery partitions will be preserved.
6. **Review before writing.** Follow the [Ubuntu Desktop installation guide](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/) to create a user and set the time zone. Read the final storage summary. Proceed only if it matches your plan. Remove the USB drive when prompted to restart.
7. **Test both systems.** Boot Ubuntu, then Windows, then Ubuntu again. Confirm your files are available in Windows. Continue with **Open your first terminal** at the end of this lesson.

**Stop before changing the disk** if Windows is missing, the installer offers only a whole-disk replacement, or you see an encryption or storage-controller warning. Review [dual boot](https://ubuntu.com/os/docs/latest/how-to/installation/dual-boot/), [BitLocker](https://ubuntu.com/desktop/docs/en/latest/reference/bitlocker-during-ubuntu-installation/) and [Intel RST](https://ubuntu.com/desktop/docs/en/latest/reference/intel-rst-during-ubuntu-installation/). A controller change can prevent Windows from booting. Docker remains available without changing those settings.

## B · Install Ubuntu on an empty drive

**New PC with an empty target drive.** Use the image, USB and live-session checks in A, steps 3 and 4. In the [desktop installer](https://ubuntu.com/desktop/docs/en/latest/tutorial/install-ubuntu-desktop/), choose interactive setup. Identify the empty target by its model and capacity. Review the proposed layout, create your account and complete installation only if all changes are confined to that empty drive. If a disk contains an existing operating system or data, stop and use a preservation route. Remove the USB when prompted, boot from the internal drive and open **Settings → System → About** to check the OS name.

## C · Decide whether native Linux fits your Mac

Open **Apple menu → About This Mac**. Apple identifies an Intel machine by **Processor** and an Apple silicon machine by **Chip**. See [Apple’s identification guide](https://support.apple.com/en-us/116943). Both types can use the matching Docker installer on a supported macOS release.

### Intel Mac

Dual boot depends on the exact model. [Boot Camp Assistant](https://support.apple.com/en-us/102622) is Apple’s Windows installer. For Ubuntu, follow this decision process.

1. Make a [Time Machine backup](https://support.apple.com/en-us/104984), check recovery access and identify whether the model has an [Apple T2 chip](https://support.apple.com/en-us/103265).
2. On a T2 Mac, [external boot restrictions](https://support.apple.com/en-us/102522) and model-specific drivers can affect installation. Review the [community T2 Ubuntu guide](https://wiki.t2linux.org/distributions/ubuntu/installation/) before considering native installation. For this course, choose D if installation would require changing security settings.
3. On a compatible older Intel Mac, use [Ubuntu’s macOS USB instructions](https://ubuntu.com/desktop/docs/en/latest/how-to/create-a-bootable-usb-stick/) with the amd64 image. Hold [Option at startup](https://support.apple.com/en-us/102603) to select the USB drive. In **Try Ubuntu**, test the keyboard, trackpad, Wi-Fi, display and storage detection.
4. Proceed only with a model-specific installation plan and a clearly identified Linux target. Preserve macOS, its APFS container, recovery data and the existing EFI system partition. If you cannot identify the intended space, exit the installer and use D. After a native installation, test both startup choices, then follow **Open your first terminal**.

### Apple silicon Mac

Use **D** for this course. An Apple silicon Mac has a different boot process and hardware support requirements. The PC amd64 USB procedure does not apply. Native Linux options exist for some models. Check the [Asahi feature matrix](https://asahilinux.org/docs/platform/feature-support/overview/) for your exact chip and the [Ubuntu Asahi community support policy](https://ubuntuasahi.org/support/) for supported releases. A model with Linux support may still lack the Ubuntu 24.04 environment used here.

## D · Keep your current operating system

Your everyday operating system is the **host**. You will practise with folders on the host before opening Ubuntu in Docker. The first lessons use a program called **Bash** to read the instructions you type.

- **Windows** — Install [Git for Windows](https://gitforwindows.org/) to get **Git Bash**. Leave the default options if you are unsure. You will use the Bash terminal first and learn Git later.
- **macOS** — Use the built-in Terminal app. The next lesson explains how to start Bash in it.
- **Linux** — Use the terminal supplied with your desktop.

You can wait until [Lesson 1.1.4](01d-docker-host.md) to install Docker. There is no need to open a container or download the course yet.

## Open your first terminal

Install [Visual Studio Code](https://code.visualstudio.com/download) for the operating system you are using now. This is the text editor we use to write files. You can leave its welcome page open. Skip any prompts to sign in or enable AI assistance.

Keep the lessons open in a browser next to your work. Start [Lesson 1.1.1](01a-first-terminal.md) when you can name the system you are using and the route you chose.

---

[Module contents](README.md) · [Course overview](../../README.md)
