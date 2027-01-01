# 1.1.4 · Prepare your computer for Docker

**Only for the Docker route.** If you already work directly in Ubuntu 24.04, continue to [Git basics](02-terminal-and-git.md).

So far you have worked on your own computer, the **host**. Later, VS Code will run programs inside an Ubuntu **container**. An **image** contains the files used to start a container. We will use a tiny test image here. Your course folder will come later.

## Windows

Install [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) with the supported WSL 2 setup. **WSL** is Microsoft's Windows Subsystem for Linux. The following Windows checks use **PowerShell**, a different shell. Open it from the Start menu. The example prompt is `PS>`. Type only the part after it.

```console
PS> wsl --version
WSL version: 2.5.9.0
Kernel version: 6.6.87.2-1
…
```

The version numbers are examples. Check the minimum on Docker's installation page. If WSL is absent, follow [Microsoft's installation instructions](https://learn.microsoft.com/en-us/windows/wsl/install) in an administrator PowerShell. For a setup that only needs WSL for Docker, the following option skips installing a separate Linux distribution.

```console
PS> wsl --install --no-distribution
…
The requested operation is successful. Changes will not be effective until the system is rebooted.
```

Restart if asked. If WSL needs an update, run the following and repeat the version check.

```console
PS> wsl --update
Checking for updates.
…
```

Start Docker Desktop. In its settings use the [WSL 2 engine](https://docs.docker.com/desktop/features/wsl/) with Linux containers. Close PowerShell and return to **Git Bash**. Restart Git Bash if it was open during installation.

## macOS

Follow [Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/). Match the download to the Intel processor or Apple chip in **About This Mac**. Move the app to Applications, start it and complete its first-run setup. Use Terminal with Bash as in Lesson 1.1.1.

## Linux host

Follow [Docker Engine for Ubuntu](https://docs.docker.com/engine/install/ubuntu/) or the [instructions for your distribution](https://docs.docker.com/engine/install/). Use an account that can run Docker and VS Code. If access fails, review [rootless Docker](https://docs.docker.com/engine/security/rootless/) or the [Linux setup guide](https://docs.docker.com/engine/install/linux-postinstall/). Docker group membership grants root-level privileges. Use an access method approved for your computer.

## Everyone on the Docker route

Wait for the Docker engine to start. In your host **Bash** terminal, ask the command-line program (the client) to contact the running engine (the server). Here and later `…` stands for omitted output. You never type it.

```console
$ docker version
Client:
 …
Server:
 …
```

Look for **both** sections. If only Client appears, check Docker Desktop or the Linux engine before continuing.

```console
$ docker run --rm hello-world
…
Hello from Docker!
…
```

`run` starts a new container. The first run downloads the image. `--rm` removes that test container when it finishes. Your practice files stay on the host.

Install the [Dev Containers extension](https://code.visualstudio.com/docs/devcontainers/containers) in VS Code. It will read the lab's container settings after you download the course. Leave the practice folder open for [your first Git snapshot](02-terminal-and-git.md).

---

[Module contents](README.md) · [Course overview](../../README.md)
