"""Run offline with Python 3 and Git. All writes are inside a temporary folder."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parent


class Tools(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="mrs git test ")
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.env = {"HOME": temp.name, "PATH": os.environ["PATH"],
                    "GIT_CONFIG_NOSYSTEM": "1", "GIT_ALLOW_PROTOCOL": "file",
                    "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "test@example.org",
                    "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "test@example.org"}
        self.root = self.home / "git"
        self.root.mkdir()

    def run_cmd(self, *args, fails=False):
        result = subprocess.run(args, cwd=self.home, env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode != 0, fails, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def repos(self, *args, **kwargs):
        return self.run_cmd(sys.executable, TOOLS / "repos.py", *args, **kwargs)

    def git(self, repo, *args):
        return self.run_cmd("git", "-C", repo, *args)

    def test_updates(self):
        origin = self.home / "source"
        self.run_cmd("git", "init", "-q", "-b", "main", origin)
        (origin / "file").write_text("one")
        self.git(origin, "add", "file")
        self.git(origin, "commit", "-qm", "First")
        name = "lab demo"
        local = self.root / name
        self.run_cmd("git", "clone", "-q", origin, local)
        self.assertIn("main  clean  origin/main +0 -0", self.repos("status"))
        (origin / "file").write_text("two")
        self.git(origin, "commit", "-qam", "Next")
        self.assertIn("+0 -1", self.repos("fetch", name))
        self.assertEqual((local / "file").read_text(), "one")
        self.repos("pull", fails=True)
        self.assertIn("advanced 1", self.repos("pull", "--all"))
        self.assertEqual((local / "file").read_text(), "two")
        self.git(local, "switch", "-c", "exercise/student")
        self.assertIn("skip: on exercise/student", self.repos("pull", name))
        self.git(local, "switch", "--detach")
        self.assertIn("skip: on (detached)", self.repos("pull", name))
        self.git(local, "switch", "main")
        (local / "notes").write_text("preserve me")
        self.assertIn("dirty", self.repos("status"))
        self.assertIn("skip: staged", self.repos("pull", name))
        self.git(local, "add", "notes")
        self.assertIn("skip: staged", self.repos("pull", name))
        self.git(local, "commit", "-qm", "Local")
        self.assertIn("local commits ahead", self.repos("pull", name))
        (origin / "file").write_text("three")
        self.git(origin, "commit", "-qam", "Third")
        self.assertIn("diverged", self.repos("pull", name))
        self.assertEqual((local / "notes").read_text(), "preserve me")
        self.assertEqual((local / "file").read_text(), "two")
        self.git(local, "branch", "--unset-upstream")
        self.assertIn("no upstream", self.repos("pull", name))
        self.repos("pull", "../elsewhere", fails=True)
        self.repos("pull", "missing", fails=True)

    def test_mounted_clone_and_ignored_files(self):
        origin = self.home / "origin"
        mounted = self.home / "mounted clone"
        self.run_cmd("git", "init", "-q", "-b", "main", origin)
        (origin / ".gitignore").write_text("calibration\n")
        self.git(origin, "add", ".gitignore")
        self.git(origin, "commit", "-qm", "Ignore local calibration")
        self.run_cmd("git", "clone", "-q", origin, mounted)
        (self.root / "course").symlink_to(mounted, target_is_directory=True)
        self.assertIn("course: main  clean", self.repos("status"))
        self.assertIn("skip: name a symlink explicitly", self.repos("pull", "--all"))
        self.assertIn("up to date", self.repos("pull", "course"))
        (mounted / ".git" / "BISECT_START").touch()
        self.assertIn("Git operation in progress", self.repos("pull", "course"))
        (mounted / ".git" / "BISECT_START").unlink()
        (mounted / "calibration").write_text("personal settings")
        (origin / "calibration").write_text("new default")
        self.git(origin, "add", "-f", "calibration")
        self.git(origin, "commit", "-qm", "Track calibration")
        self.assertIn("merge failed", self.repos("pull", "course", fails=True))
        self.assertEqual((mounted / "calibration").read_text(), "personal settings")

    def test_links(self):
        clone = self.root / "test clone"
        tool = clone / "tools/git/link_workspace.sh"
        tool.parent.mkdir(parents=True)
        shutil.copyfile(TOOLS / tool.name, tool)
        packages = ["examples/ros2_ws/src/mrs_source", "examples/ros2_ws/src/mrs_reader",
                    "robots/mrs_models", "robots/mrs_sim", "robots/mrs_control"]
        for folder in packages:
            (clone / folder).mkdir(parents=True)
            (clone / folder / "package.xml").write_text("<package/>")
        self.run_cmd("bash", tool)
        self.run_cmd("bash", tool)
        for folder in packages:
            link = self.home / "ros_ws/src" / Path(folder).name
            self.assertTrue(link.samefile(clone / folder))
            self.assertFalse(link.readlink().is_absolute())
        conflict = self.home / "another ws/src/mrs_control"
        conflict.mkdir(parents=True)
        self.run_cmd("bash", tool, conflict.parent.parent, fails=True)
        self.assertTrue(conflict.is_dir())
        self.assertFalse((conflict.parent / "mrs_source").exists())
        broken = self.home / "old ws/src/mrs_reader"
        broken.parent.mkdir(parents=True)
        broken.symlink_to("missing-folder")
        self.run_cmd("bash", tool, broken.parent.parent, fails=True)
        self.assertEqual(str(broken.readlink()), "missing-folder")
        self.assertFalse((broken.parent / "mrs_source").exists())


if __name__ == "__main__":
    unittest.main()
