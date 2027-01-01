# 1.2b · Work with GitHub, pull requests and Copilot

Use the branch and the encoder test from [Lesson 1.2](02-terminal-and-git.md). Start locally. Publishing to GitHub and using Copilot are optional. The terminal exercise works without either.

## Check every clone from one terminal

Keep each clone directly under `~/git`. Read [repos.py](../../tools/git/repos.py) and predict the effect of each command before running it.

```bash
export LAB="$HOME/git/robotics-training"
cd ~/git
python3 robotics-training/tools/git/repos.py status
python3 robotics-training/tools/git/repos.py fetch robotics-training
python3 robotics-training/tools/git/repos.py pull robotics-training
```

The final command should **skip** your exercise branch. The helper adapts the lab's multi-repository scripts to keep branch selection, commits and pushes under your control.

| Command | Effect |
|---|---|
| `status` | Read the branch, dirty state and cached upstream counts for every direct clone. `+2 -1` means two local-only commits and one upstream-only commit. |
| `fetch NAME` | Refresh the clone's `origin` references. Files in the working tree stay in place. |
| `pull NAME` | Fetch and fast-forward a clean, checked-out `main` tracking `origin/main`. Skip local commits, divergence, pending Git operations, detached HEAD and other branches. |
| `pull --all` | Apply that same rule to all direct clones. Inspect the list first and use this only when you trust all of them. Name a symlinked Docker checkout explicitly. |

For example, `python3 robotics-training/tools/git/repos.py pull robotics-training other-repo` selects two folders. Substitute a real second clone. A skip is expected when you have work in progress. For a failure, enter that folder and inspect `git status` and `git remote -v`. You can exercise both helpers offline with `python3 "$LAB/tools/git/test_tools.py"` in temporary repositories.

## Bring a lab change into your exercise

After fetching, check what changed. Three dots show your work since the common ancestor. Two dots in the log select commits on the right that are absent on the left.

```bash
cd "$LAB"
git status -sb
git diff --stat origin/main...HEAD
git log --oneline HEAD..origin/main
git log -S 'def radians' --oneline -- examples/programming/py/src
```

If lab updates are available, finish and commit your work first. Stop running nodes. With a clean working tree, update your local base and switch back. Replace `ada` with your ID.

```bash
git switch main
python3 tools/git/repos.py pull robotics-training
git switch exercise/ada
git status -sb
```

Only after verifying the update and the active branch, run `git merge main` to integrate the lab changes. If there is a conflict, inspect `git status`, resolve each file and stage it before `git merge --continue`. To abandon an in-progress merge started from a clean tree, use `git merge --abort`. Run the encoder test again. To stage one change at a time, try `git add -p`.

## Inspect a solution without switching branches

First complete the exercise and explain the result. To compare the lab's approach, read the solution index directly from the fetched branch.

```bash
cd "$LAB"
git fetch origin
git show origin/solution:solutions/README.md
git diff --stat origin/main...origin/solution -- solutions/
git branch --show-current
```

For a side-by-side comparison, open a [second worktree](https://git-scm.com/docs/git-worktree) in an unused directory with `git worktree add --detach "$HOME/training-reference" origin/solution`. Keep it outside `~/ros_ws/src` to avoid duplicate packages. When finished, check its status and use `git worktree remove "$HOME/training-reference"` from your course checkout if the reference tree is clean.

## Optional · Review your own pull request

1. [Fork the course](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project) to your account. Public forks expose your branch and commit metadata. Keep sensitive work local.
2. Leave `origin` pointing at the lab. Copy your fork's clone URL and add it with `git remote add mine https://github.com/YOUR-USERNAME/robotics-training.git`. Verify both remotes with `git remote -v`.
3. Check `git branch --show-current` and `git diff origin/main...HEAD`. If you intend to publish your exercise, use `git push -u mine exercise/ada` with your actual branch name. Its upstream becomes `mine/exercise/ada`.
4. [Open a draft pull request](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request). Explicitly choose **your fork** as both repositories, `main` as the base and your exercise branch as the comparison. GitHub may default to the lab as the base. Verify before submitting.
5. In **Files changed**, explain the expected angle, the failure you provoked and the test command. Keep the draft in your fork for practice. A lab contribution is a separate decision.

## Optional · Check what Copilot can actually infer

Use a public training example after completing it independently. Review [Copilot setup](https://code.visualstudio.com/docs/setup/copilot) and [VS Code's feature guide](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet). Available features depend on your account, plan and organization settings.

| Feature | Try it on this repository |
|---|---|
| Inline completion | Start a second test case for negative ticks. Read the suggestion. Tab accepts it and Esc dismisses it. Verify the sign and units yourself. |
| Ask in VS Code | Attach the encoder implementation and test. Ask for the file, class and exact line that set the default resolution. Verify the answer with `git grep -n '4096' -- examples/programming/py/src`. |
| Local agent | An agent can edit files and invoke tools. Ask for a plan first, examine requested permissions and review the full working tree. Use a disposable branch for experiments. |
| [GitHub code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) | If available, request Copilot as a reviewer on your fork's draft. Pick one suggestion and decide whether the test evidence supports it. |
| [Cloud agent](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github) | A delegated task runs remotely and can produce a pull request. A remote run cannot establish that your local camera, ROS graph or robot works. |

A maintainer can put [repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions?tool=vscode) in `.github/copilot-instructions.md`. Try explaining why “Target ROS 2 Jazzy. Keep inverse dynamics in the external controller. Show the build and test commands.” gives a reviewer concrete checks. Instructions alone cannot enforce the architecture.

**Independent check.** Close chat. Locate the conversion, predict the result for a different encoder resolution and rerun the test. Use `git status -sb`, `git diff` and `git diff --cached` to account for every file. Explain which branch and remote would receive your next push.

**Git references** · [Status](https://git-scm.com/docs/git-status) · [Fetch](https://git-scm.com/docs/git-fetch) · [Fast-forward and merge](https://git-scm.com/docs/git-merge)

---

[Module contents](README.md) · [Course overview](../../README.md)
