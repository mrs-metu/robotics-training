# 1.2 · Clone the course, branch and link ROS packages

Your first change will be a test for a wheel encoder. Keep it in a personal branch. The same checkout will later supply both your ROS nodes and the simulator.

## 1. Start in Ubuntu

Use Bash in Ubuntu or the running course container. Open a terminal with **Ctrl+Alt+T** on Ubuntu or **Terminal → New Terminal** in VS Code.

```bash
. /etc/os-release
echo "$PRETTY_NAME"
pwd
ls -la
sudo apt update
sudo apt install git python3 curl locales software-properties-common
mkdir -p "$HOME/git"
```

| Try this | What you should find |
|---|---|
| `cd ~`, then `pwd` | Your home directory, also named by `$HOME`. |
| `cd ~/git`, then `ls -a` | Your repository folders, including hidden entries. |
| `command -v git` | An executable, generally under `/usr/bin`. |
| `ls /usr/lib`, `ls /usr/include` | Libraries and C/C++ headers respectively. |
| `ls /opt/ros/jazzy` | ROS 2 files after Lesson 1.5. |

Use Tab to complete names, Ctrl+R to search command history, Ctrl+C to interrupt a process and `cd -` to return to the previous directory. Split the terminal into three views for **Simulation**, **Control** and **Measurement**. Change directories in one view. Check `pwd` in the other two.

## 2. Keep one checkout

**Native Ubuntu.** If you cloned the course in Lesson 1.1, skip this block. Otherwise, clone once into an unused directory.

```bash
cd ~/git
git clone https://github.com/mrs-metu/robotics-training.git
```

**Dev Container.** Clone the project on the host before reopening it in the container. The container mounts the checkout and links it to your Ubuntu home directory automatically. Check with `ls -ld ~/git/robotics-training`. In **a new container terminal at the mounted course root**, run this once if `~/git/robotics-training` is missing. Verify that the printed remote belongs to the course before creating the link.

```bash
pwd
git remote -v
test -d .git && test -d modules && ln -srT -- "$PWD" "$HOME/git/robotics-training"
```

After rebuilding a container, repeat the workspace linking step below if needed. Keep your commits in the mounted clone. A ZIP download lacks Git history and remote branches.

**Both paths.** Set `LAB` in each new terminal. An exported variable belongs to that shell and its children. Later, `source /opt/ros/jazzy/setup.bash` will run a script in the current shell to set ROS variables.

```bash
export LAB="$HOME/git/robotics-training"
cd "$LAB"
git rev-parse --show-toplevel
git remote -v
git branch -a
git status -sb
```

Expect the course root, `origin` pointing to `mrs-metu/robotics-training`, and a clean `main` branch tracking `origin/main`. The root can resolve to the mounted path in Docker. Stop if you see unrelated work or another repository.

## 3. Create your own branch from main

Replace `ada` with a short ID throughout both lessons. Run the next block once from a clean checkout. A fast-forward moves the branch to a later commit in the same history. If Git refuses, inspect `git log --graph --oneline --all -12` before continuing.

```bash
cd "$LAB"
git switch main
git pull --ff-only origin main
git switch --no-track -c exercise/ada main
git branch --show-current
git config user.name
git config user.email
```

Check for `exercise/ada` before editing. If a name or email is missing, set it in this repository with `git config user.name "Your Name"` and `git config user.email "you@example.org"`. Use your own details. Commit identities become visible when you publish. On future visits use `git switch exercise/ada` to resume the existing branch.

## 4. Commit an encoder test

Find the conversion and read the [current tests](../../examples/programming/check_encoder.py). A full revolution is 4,096 counts. What angle should 512 counts produce? Write your prediction in radians before running anything.

```bash
cd "$LAB"
git grep -n 'def radians' -- examples/programming/py/src
cat examples/programming/check_encoder.py
PYTHONPATH="$LAB/examples/programming/py/src" /usr/bin/python3 examples/programming/check_encoder.py
```

This one command uses the local library source. Module 2 will teach how to install the package. Open `examples/programming/check_encoder.py`. In `test_signed_angles`, add a tuple for 512 counts alongside the existing cases. Deliberately try a wrong prediction first. Rerun the last command and locate the failing subtest. Correct the expected angle and run it again. Expect **3 tests, OK**. The new tuple adds a subtest to an existing method.

```bash
git diff -- examples/programming/check_encoder.py
git add -- examples/programming/check_encoder.py
git diff --cached
git status -sb
git commit -m "Check the encoder angle at one eighth of a turn"
git show --stat HEAD
git show HEAD~1:examples/programming/check_encoder.py
```

Explain why `git diff` can be empty while `git diff --cached` still shows your edit. To unstage the file while keeping your edits **before** committing, use `git restore --staged -- examples/programming/check_encoder.py`. A local commit needs no GitHub account or push.

## 5. Link packages into a separate ROS workspace

Keep the repository in `~/git` and the build products in `~/ros_ws`. Try one link by hand if the destination is unused.

```bash
mkdir -p "$HOME/ros_ws/src"
ln -srT -- "$LAB/examples/ros2_ws/src/mrs_source" "$HOME/ros_ws/src/mrs_source"
readlink "$HOME/ros_ws/src/mrs_source"
readlink -f "$HOME/ros_ws/src/mrs_source"
```

GNU `ln -sr` creates a symbolic link with a relative target. Adding `-T` treats the final argument as the exact link name, protecting against accidentally creating a nested link inside an existing directory. If a path already exists, inspect it with `ls -ld` and `readlink -f`.

Use the [workspace helper](../../tools/git/link_workspace.sh) to check all five paths and create missing links. Run it twice to confirm the result stays the same.

```bash
bash "$LAB/tools/git/link_workspace.sh"
bash "$LAB/tools/git/link_workspace.sh"
ls -l ~/ros_ws/src
```

| Source inside the clone | Package names under `~/ros_ws/src` |
|---|---|
| `examples/ros2_ws/src` | `mrs_source`, `mrs_reader` |
| `robots` | `mrs_models`, `mrs_sim`, `mrs_control` |

The script stops on a conflicting path. To keep an existing workspace intact, pass a separate path such as `bash "$LAB/tools/git/link_workspace.sh" "$HOME/training_ws"` and use that workspace in later commands. Build after installing the dependencies. Stop running nodes before changing branches. The links follow the active checkout, so rebuild affected packages and source the new workspace in fresh terminals after a change.

**Independent check.** Show which commit contains your test, identify the line that converts ticks to radians and prove that `~/ros_ws/src/mrs_source/package.xml` and its counterpart in the checkout are the same file using `test FILE1 -ef FILE2 && echo same`.

---

[Next · GitHub and Copilot](02b-github-and-copilot.md) · [Module contents](README.md) · [Course overview](../../README.md)
