#!/usr/bin/env python3
"""Inspect sibling clones and optionally advance clean main branches under ~/git."""
import argparse
import os
from pathlib import Path
import subprocess
import sys


def git(repo, *argv):
    # Run commands in the selected clone even if called from a different repository.
    env = {k: v for k, v in os.environ.items() if k not in (
        "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE")}
    env["GIT_TERMINAL_PROMPT"] = "0"
    result = subprocess.run(
        ["git", "-C", str(repo), *argv], stdin=subprocess.DEVNULL, env=env,
        capture_output=True, text=True, errors="replace", timeout=90, check=True)
    return result.stdout.rstrip("\n")


def status(repo):
    output = git(repo, "status", "--porcelain=v2", "--branch", "--ahead-behind",
                 "--untracked-files=normal", "--ignore-submodules=none")
    headers = {}
    dirty = False
    for line in output.splitlines():
        if line.startswith("# branch."):
            field, _, value = line[9:].partition(" ")
            headers[field] = value
        else:
            dirty = True
    branch = headers.get("head", "unknown")
    upstream = headers.get("upstream", "no upstream")
    counts = headers.get("ab", "")
    summary = f"{branch}  {'dirty' if dirty else 'clean'}  {upstream} {counts}".rstrip()
    return branch, dirty, upstream, summary


def skip_reason(repo):
    branch, dirty, upstream, _ = status(repo)
    if branch != "main":
        return f"on {branch}, expected main"
    if dirty:
        return "staged, modified or untracked files"
    if upstream != "origin/main":
        return f"tracking {upstream}, expected origin/main"
    state = Path(git(repo, "rev-parse", "--absolute-git-dir"))
    for marker in ("MERGE_HEAD", "REVERT_HEAD", "CHERRY_PICK_HEAD", "BISECT_START",
                   "rebase-merge", "rebase-apply", "sequencer", "index.lock"):
        if (state / marker).exists():
            return f"Git operation in progress ({marker})"
    return None


def advance(repo):
    reason = skip_reason(repo)
    if reason:
        return "skip: " + reason
    # Request this exact branch. A deleted remote branch cannot yield a stale update.
    git(repo, "fetch", "--no-tags", "--no-prune", "--no-recurse-submodules",
        "origin", "refs/heads/main:refs/remotes/origin/main")
    reason = skip_reason(repo)
    if reason:
        return "skip: " + reason
    target = git(repo, "rev-parse", "--verify", "refs/remotes/origin/main")
    ahead, behind = map(int, git(repo, "rev-list", "--left-right", "--count",
                                 "HEAD..." + target).split())
    if ahead:
        return "skip: diverged" if behind else "skip: local commits ahead"
    if not behind:
        return "up to date"
    git(repo, "merge", "--ff-only", "--no-autostash", "--no-overwrite-ignore", target)
    return f"advanced {behind} commit(s) to {target[:10]}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["status", "fetch", "pull"])
    parser.add_argument("names", nargs="*", help="folder names immediately below the root")
    parser.add_argument("--root", type=Path, default=Path.home() / "git")
    parser.add_argument("--all", action="store_true", help="include all direct clones")
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error(f"missing directory: {args.root}")
    if args.all and args.names:
        parser.error("choose --all or name individual clones")
    if args.action != "status" and not (args.all or args.names):
        parser.error("name trusted clones or explicitly request --all")
    if any(name in ("", ".", "..") or "/" in name for name in args.names):
        parser.error("provide folder names, not paths")

    selected = [args.root / name for name in args.names] if args.names else sorted(args.root.iterdir())
    failed = False
    for repo in selected:
        # A user may explicitly name the link to the mounted Docker checkout.
        if repo.is_symlink() and not args.names and args.action != "status":
            if (repo / ".git").exists():
                print(f"{repo.name}: skip: name a symlink explicitly")
            continue
        if not (repo / ".git").exists():
            if args.names:
                print(f"{repo.name}: missing Git checkout", file=sys.stderr)
                failed = True
            continue
        try:
            if args.action == "fetch":
                git(repo, "fetch", "--no-tags", "--no-prune", "--no-recurse-submodules", "origin")
            result = advance(repo) if args.action == "pull" else status(repo)[3]
            print(f"{repo.name}: {result}")
        except (OSError, subprocess.SubprocessError) as exc:
            # Avoid printing URLs from Git errors in a shared terminal.
            step = exc.cmd[3] if isinstance(exc, subprocess.CalledProcessError) else args.action
            print(f"{repo.name}: {step} failed. Inspect this clone individually.", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
