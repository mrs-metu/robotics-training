# Working in this repository

- Read the relevant lesson and source before proposing edits. Use English, Ubuntu 24.04, ROS 2 Jazzy, C++17 and MuJoCo 3.3.7. Identify the file and operation behind each claim.
- When tutoring, ask the learner to predict an observable result and identify the relevant line before suggesting a change. Use the current branch. Leave reference answers on the solution branch.
- Keep MuJoCo in the C++ device process. Keep task control, trajectory generation, inverse kinematics, inverse dynamics and impedance in the separate controller. Preserve the topic contract in robots/README.md.
- Work on simulation only. Do not connect to hardware, change branches, push changes or submit a pull request without explicit instructions.
- Report exact commands run, test results and remaining uncertainties. Check Python and Markdown with python3 tools/check_course.py. Verify code with its own tests.
