# MRS Lab · Robotics programming

**A self-directed introduction for undergraduate researchers**

Begin with an empty folder and one wheel reading. By the end you will be able to start a simulated robot from a fresh terminal. Follow a measurement from a joint to a plot. Find the line that changes the command, predict the effect of a small edit and verify it with a new run. These are the skills you will demonstrate at the end of this course.

**[Start with the first lesson](modules/01-environment/01-choose-a-platform.md)** · [Browse the code](examples/README.md) · [How to edit the course](CONTRIBUTING.md) · [Lesson template](templates/lesson.md)

## Choose a module

The suggested schedule spans 12 weeks. Work remotely at your own pace. You will need a computer. No programming or terminal experience is required. You can complete the course without a robot or webcam. The camera exercise offers a simulated source and an optional live webcam.

| Weeks | Module | What you will demonstrate |
|---|---|---|
| 1–2 | [01 · Setting up the environment](modules/01-environment/README.md) | Navigate folders, write a script, use Git and verify ROS 2 Jazzy Desktop Full on Ubuntu or in Docker. |
| 3–5 | [02 · Building and packaging software](modules/02-programming/README.md) | Compare Python and C++ side by side. Give two encoders independent calibrations, override a sensor method and protect a shared measurement. |
| 6–8 | [03 · ROS 2 fundamentals](modules/03-ros2/README.md) | Connect C++ and Python nodes, diagnose a silent topic, build an rqt panel and track a red marker. |
| 9–12 | [04 · Robotics and simulation](modules/04-robotics/README.md) | Move an FR3 in RViz and command the FR3, UR5e and Go1 in MuJoCo through ROS 2. Build a two-wheel robot and test its external C++ controller. |

## How to work

1. **Read** one command and the example result underneath it. On your next attempt, hide the results and predict what you will see.
2. **Type** the command yourself. Wait for the result. If it differs, check your current folder and compare the exact spelling before continuing.
3. **Change** one thing on your own. Read the relevant manual or use built-in help. Do the first attempt independently. Try the optional Copilot review only after you can explain the change.
4. **Repeat** the experiment in a new terminal on a different day. Save a working commit and a short observation. Keep recordings in `runs/`.

There are no weekly submissions. When you can make a small change and explain the resulting measurement independently, practise the [ten-minute demonstration](modules/04-robotics/09-terminal-demonstration.md) at the end of Module 04.

## Where to begin

Read the first pages online. You will learn to [open a terminal](modules/01-environment/01a-first-terminal.md), [move between folders](modules/01-environment/01b-folders-and-paths.md) and [write a script](modules/01-environment/01c-files-and-scripts.md). Then [save your own work with Git](modules/01-environment/02-terminal-and-git.md). You can do all of this without a GitHub account.

Once you understand your first commit, [clone the course and create a branch](modules/01-environment/02a-clone-the-course.md). The ZIP is useful for reading offline. A Git clone also gives you the history and access to the public `solution` branch.

## Read and practise

Select any command as ordinary text. The prompt is a visual cue. To keep the line breaks when selecting several paragraphs and their results, open **Plain text** at the top of a lesson on the training site. Run one command at a time in the indicated terminal.

Compare [two encoder classes](modules/02-programming/01b-objects.md), [copies and references](modules/02-programming/04-objects-and-threads.md), [sensor subclasses](modules/02-programming/04a-sensors.md) and [two worker threads](modules/02-programming/04b-threads.md) in Python and C++. Each pair uses the same inputs. Predict the output in one language and use the other to check it.

## Returning to your work

- [Use the Bash shortcuts](modules/01-environment/02b-github-and-copilot.md) to inspect your projects from any folder.
- [Compare your work and try Copilot](modules/01-environment/02f-review.md).
- [Set up ROS 2 in Bash once](modules/01-environment/05-install-ros.md) so each new terminal knows where to find Jazzy.
- [Check your terminals](modules/01-environment/06-check-the-environment.md) before you run ROS 2 examples.
- In Module 3, [create your ROS workspace](modules/03-ros2/01-workspace.md) and [link your packages](modules/03-ros2/01a-workspace-links.md).
- [Run the two-wheel car, FR3, UR5e or Go1](modules/04-robotics/02-reference-simulation.md). The [device interface](robots/README.md) describes the simulator and the separate controller. Keep hardware disconnected for these local simulations.

The course uses Ubuntu 24.04, ROS 2 Jazzy, C++17, Python 3.12 and MuJoCo 3.3.7.
