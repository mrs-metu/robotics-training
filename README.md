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
| 9–12 | [04 · Robotics and simulation](modules/04-robotics/README.md) | Command an FR3, UR5e and Go1 through ROS 2. Build a two-wheel robot and test its external C++ controller. |

## How to work

1. **Predict** one measurable result before running an example. Include its unit.
2. **Run** the supplied example from your copy of the repository. Use the source links in the lesson to find the operation that produced the result.
3. **Change** one thing on your own. Read the relevant manual or use built-in help. Do the first attempt independently. Try the optional Copilot review only after you can explain the change.
4. **Repeat** the experiment in a new terminal on a different day. Save a working commit and a short observation. Keep recordings in `runs/`.

There are no weekly submissions. When you can make a small change and explain the resulting measurement independently, practise the [ten-minute demonstration](modules/04-robotics/09-terminal-demonstration.md) at the end of Module 04.

## Clone the course

Use [Lesson 1.1](modules/01-environment/01-choose-a-platform.md) to choose native Ubuntu 24.04 or Docker. The course uses ROS 2 Jazzy, C++17, Python 3.12 and MuJoCo 3.3.7. In a native Ubuntu terminal, start here once. Replace `ada` with your own ID.

```bash
mkdir -p ~/git
cd ~/git
git clone https://github.com/mrs-metu/robotics-training.git
cd robotics-training
git switch --no-track -c exercise/ada main
export LAB="$HOME/git/robotics-training"
bash "$LAB/tools/git/link_workspace.sh"
```

If you already have the clone or branch, resume it in [Lesson 1.2](modules/01-environment/02-terminal-and-git.md). The ZIP is useful for offline reading. Clone with Git to access the history and compare your work with the public `solution` branch. See [GitHub and Copilot](modules/01-environment/02b-github-and-copilot.md) for the optional review workflow.

## Run the robots

After installing the [development tools](modules/01-environment/03-build-tools-and-python.md) and [ROS 2 packages](modules/01-environment/05-install-ros.md), open a new terminal with the virtual environment inactive.

```bash
export LAB="$HOME/git/robotics-training"
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=46 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
bash "$LAB/tools/build_robots.sh"
source ~/ros_ws/install/local_setup.bash
ros2 launch mrs_sim robot.launch.py robot:=diff_drive controller:=true
```

The car is included. [Lesson 4.2](modules/04-robotics/02-reference-simulation.md) adds a second terminal to test movement and a one-time download for the three Menagerie robots. Open the [device interface](robots/README.md) to see what each process does. All motion examples are for local simulation with hardware disconnected.
