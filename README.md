# MRS Lab · Robotics programming

**A self-directed introduction for undergraduate researchers**

Start a simulated robot from a fresh terminal. Follow a measurement from a joint to a plot. Find the line that changes the command, predict the effect of a small edit and verify it with a new run. These are the skills you will demonstrate at the end of this course.

**[Start with the first lesson](modules/01-environment/01-choose-a-platform.md)** · [Browse the code](examples/README.md) · [How to edit the course](CONTRIBUTING.md) · [Lesson template](templates/lesson.md)

## Choose a module

The suggested schedule spans 12 weeks. Work remotely at your own pace. You will need a computer and some experience with loops, functions and arrays. You can complete the course without a robot or webcam. The camera exercise offers a simulated source and an optional live webcam.

| Weeks | Module | What you will demonstrate |
|---|---|---|
| 1–2 | [01 · Setting up the environment](modules/01-environment/README.md) | Choose native Ubuntu or Docker, use Git and verify a ROS 2 Jazzy Desktop Full installation. |
| 3–5 | [02 · Building and packaging software](modules/02-programming/README.md) | Package one encoder calculation in C++ and Python and locate the code that each program uses. |
| 6–8 | [03 · ROS 2 fundamentals](modules/03-ros2/README.md) | Connect C++ and Python nodes, diagnose a silent topic, build an rqt panel and track a red marker. |
| 9–12 | [04 · Robotics and simulation](modules/04-robotics/README.md) | Run a MuJoCo arm, change its controller, record the response and extend the system. |

## How to work

1. **Predict** one measurable result before running an example. Include its unit.
2. **Run** the supplied example from your copy of the repository. Use the source links in the lesson to find the operation that produced the result.
3. **Change** one thing on your own. Read the relevant manual or use built-in help. Practise without coding agents or generated completions.
4. **Repeat** the experiment in a new terminal on a different day. Save a working commit and a short observation. Keep recordings in `runs/`.

There are no weekly submissions. When you can make a small change and explain the resulting measurement independently, practise the [ten-minute demonstration](modules/04-robotics/09-terminal-demonstration.md) at the end of Module 04.

## Open this repository

Use **Download ZIP** on the course site or **Code → Download ZIP** on GitHub. Read the Markdown files directly in GitHub or use **Open Preview** in VS Code. If you received a ZIP, extract the whole folder first. Open the folder containing this README, not an individual example. Each module has its own contents page, lessons and annotated references.

The exercises target Ubuntu 24.04 LTS, ROS 2 Jazzy, C++17, Python 3.12 and VS Code. Module 01 covers installation. In shell examples, `LAB` is the absolute path of this folder. Start from the repository root each time you open a terminal.

```bash
export LAB="$PWD"
```

For ROS terminals, follow the [environment check](modules/01-environment/06-check-the-environment.md). For standalone Python exercises, use the virtual environment defined in [Lesson 1.3](modules/01-environment/03-build-tools-and-python.md).

## Which robot is this?

The baseline is the public ROS 2 Control MuJoCo two-joint demonstration. Module 04 includes a separate magnetic rotor experiment and an explicit guide for moving to the lab's own system. All motion commands in this repository are for local simulation only. Keep hardware drivers disconnected.
