# Maintaining the MRS robotics course

You can edit a lesson directly on GitHub or in your editor. GitHub renders the Markdown directly. A separate GitHub Pages workflow builds the training site from these same files. Edit each lesson once. No changes to a lab website are needed.

## Find the right file

| Change | Edit |
|---|---|
| Course sequence or schedule | [Course overview](README.md) |
| Order of lessons in one module | The `README.md` inside its folder under [modules](modules/) |
| Explanation, command or exercise | The individual lesson in that folder |
| Runnable example | The original file under [examples](examples/) |
| Software dependency | [Python requirements](requirements.txt), [container configuration](.devcontainer/devcontainer.json) or the relevant [installation lesson](modules/01-environment/README.md) |
| Course site design | [Home page](site/home.html), [page frame](site/frame.html), [styles](site/course.css) and [interactive controls](site/course.js) |
| Resources | The module's references lesson |
| Lab-specific simulation interface | [Lesson 4.7](modules/04-robotics/07-adapt-to-the-lab.md) and the matching example files |

## Edit a lesson

For example, to change the ROS 2 reader offset, edit the [YAML file](examples/ros2_ws/src/mrs_reader/config/reader.yaml) and update the expected reading in [Lesson 3.5](modules/03-ros2/05-parameters-and-launch.md). Check the two nodes from a new terminal. Keep the implementation in the example and link to it from the lesson.

On GitHub, choose the file, use **Edit**, preview the change and create a branch for review. For changes across several files, use the same branch. In a local clone, one way to start is:

```bash
git switch -c lesson/reader-offset
# Edit and test the files.
git diff
python3 tools/check_course.py
git add examples/ros2_ws/src/mrs_reader/config/reader.yaml modules/03-ros2/05-parameters-and-launch.md
git diff --cached
git commit -m "Update the reader calibration example"
```

## Write terminal examples

Give a reason to run each command before showing it. Use [the lesson template](templates/lesson.md). Each `console` block begins with `$ ` for Bash or `PS> ` for PowerShell, one command and a newline. Follow it with the example output, `(no output)` or `(running silently)`. Separate consecutive commands, even when the first one prints nothing. Show the prompt only once in each block. Label source snippets with their filename and language. Leave comments in the file they explain.

On the training page the result is visible by default. Readers can hide it to test themselves. Check the page and the Markdown preview. A learner should be able to tell what to type, what to save and when to switch terminals.

Module 1 also produces a terminal illustration for every console block. Edit the transcript and rebuild to refresh it. The renderer follows successful `cd` commands. When an exercise switches terminals, put a comment like `<!-- terminal-start: ~/mrs-practice -->` on a separate line immediately before the next block, with a blank line on each side. Check the prompt and output in both views.

## Display matching programs

Save each runnable program in `examples/programming/oop/`. In the lesson, link both files for GitHub readers. Add the following marker on its own line to put the programs next to each other on the training page.

```text
<!-- compare: examples/programming/oop/encoder.py | examples/programming/oop/encoder.cpp -->
```

The site reads both files at build time. For shorter comparisons, use two adjacent fenced code blocks with `python` first and `cpp` second. The layout stacks them on small screens.

Use ordinary text selection for commands, source and output. The **Plain text** link gives each lesson a continuous text view for copying longer passages with their line breaks. Keep copy buttons and clipboard event handlers out of the lesson templates.

## Add a lesson

1. Copy the [lesson template](templates/lesson.md) into the appropriate module. Use a descriptive name such as `05b-sensor-calibration.md` for an insertion after Lesson 3.5. Use decimal numbers in the heading and the module table. For example, list 3.5.1 and 3.5.2 immediately under 3.5. The site nests these entries automatically. Keep existing filenames so old bookmarks still work.
2. Describe one observable outcome. Give the starting files, terminal commands, expected value and units, one change to try independently and one diagnostic question.
3. Link to the editable example using a path relative to the lesson. For a top-level lesson in a module, the examples directory is `../../examples/`. Put additional reading in the module's references lesson. Keep the ROS 2 module specific to the selected ROS 2 distribution.
4. Add a row to that module's contents table where students should encounter it. The table sets the reading order.
5. Run the local checker from the project root. Test changed commands in a fresh shell. Identify any part that still needs an Ubuntu, display or ROS runtime check in your pull request.

To add a whole module, create a new directory in `modules/`, add a `README.md` with its lesson links, then link that index from the course overview. Use the existing modules as examples. No central navigation script needs editing.

## Review the change

- Write English instructions, code comments and output labels. Keep hardware tests separate from simulation-only steps.
- Check that a learner can identify which operation changed and measure its effect.
- Leave bags, plots, virtual environments and build products out of the repository. The supplied [.gitignore](.gitignore) covers the standard locations.
- `python3 tools/check_course.py` uses the Python standard library. It checks internal paths, module indexes and basic source syntax. It does not fetch external links, install anything, compile C++ or launch ROS.

## Refresh the robot meshes

The course includes the RViz meshes. For a model update, first verify the pinned MuJoCo cache with `python3 robots/mrs_models/fetch_models.py --check`. Use a separate maintenance environment with the versions listed in [the URDF exporter](tools/export_urdf.py). Run `python3 tools/export_urdf.py`, review the URDF and STL changes together and rebuild the ROS package. Compare each measurement frame in RViz and MuJoCo with the [model lab](robots/mrs_models/README.md). Keep the license notices with the package.

## Preview the training site

The builder uses Python 3.10 or newer and [Pandoc](https://pandoc.org/installing.html). It generates a separate page for each lesson and source example, with relative links that work under a project URL. The sequence, weeks and descriptions come from the README tables. Keep their link format intact. Use a Git checkout. If all you have is the source ZIP, extract it, open the folder that contains this file and initialize it as a new local repository with `git init -b main`. Review the files and stage only the course sources.

Run these commands in the checkout after staging new source files. The preview reads the current working copy of tracked files. Review `git ls-files` carefully since the ZIP for students includes all tracked files. Never add recordings, private data or credentials.

```bash
git status --short
python3 tools/check_course.py
python3 tools/build_site.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Visit [the local preview](http://127.0.0.1:8000/). Check the lesson links, follow an example into its source and try the arm slider. Stop the server with Ctrl+C. The generated `dist/` directory is ignored. Rebuild from a clean checkout for release.

## Publish this project on GitHub Pages

Use a dedicated **robotics_tutorials** repository. Its project site and deployment are independent of any organization or account homepage. In this project alone, open **Settings → Pages** and choose **GitHub Actions** as the build source. The [Pages workflow](.github/workflows/pages.yml) builds from `main` on every push. Use **Actions → Publish training → Run workflow** for the first build if you enabled Pages after uploading the source. GitHub shows the site address on the deployment. Confirm the site loads, check the download and open a nested lesson.

The workflow has read access to repository contents. The deploy job alone requests the Pages and identity permissions needed to release the static site. See [GitHub’s setup instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) and [custom workflow guide](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

For example screenshots, run the commands in the corresponding lesson. State the ROS or MuJoCo version, whether the image is a measurement or a specified pose, and any visual adjustments. Store the final figures in `docs-assets/` and give each an informative alt text. Keep the source logs outside Git.

## Maintain exercises and answers

Keep runnable starting points on `main`. Students create `exercise/<id>` in a local clone or fork. Keep worked solutions under `solutions/` on the public `solution` branch. Merge updated main into solution after a release and rerun the examples there. Keep answers out of pull requests to main. The public branch makes comparison possible at any time.

Check [the device interface](robots/README.md) when changing a robot. The launch file may start both processes. The controller must build without MuJoCo, and the device must operate with `controller:=false`. Run the [four movement checks](tools/check_robot.py), the [device checks](tools/check_ports.py), the [policy tests](robots/mrs_control/check_policy.cpp) and the [offline Git helper tests](tools/git/test_tools.py) when changing these boundaries.
