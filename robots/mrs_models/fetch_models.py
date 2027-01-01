#!/usr/bin/env python3
"""Cache just the files needed by three pinned MuJoCo Menagerie scenes."""

import argparse
import hashlib
import http.client
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import NamedTemporaryFile
import time
from urllib.request import urlopen

REVISION = "75baad4273c9baa79bbafd158a96098831a96b3a"
SOURCE = f"https://raw.githubusercontent.com/google-deepmind/mujoco_menagerie/{REVISION}"
FOLDERS = {"fr3": "franka_fr3", "ur5e": "universal_robots_ur5e", "go1": "unitree_go1"}
MANIFEST = Path(__file__).with_name("SHA256SUMS")


def download(url, path, expected):
    """Publish a file only after validating the entire response."""
    path.parent.mkdir(parents=True, exist_ok=True)
    for attempt in range(4):
        tmp = None
        try:
            digest = hashlib.sha256()
            with urlopen(url, timeout=45) as response:
                with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
                    tmp = Path(stream.name)
                    while chunk := response.read(256 * 1024):
                        digest.update(chunk)
                        stream.write(chunk)
            if digest.hexdigest() != expected:
                raise OSError(f"SHA-256 mismatch for {url}")
            tmp.replace(path)
            return
        except (OSError, http.client.HTTPException):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)
        finally:
            if tmp:
                tmp.unlink(missing_ok=True)


def ensure_file(cache, entry, offline):
    expected, relative = entry.split("  ", 1)
    robot, name = relative.split("/", 1)
    path = cache / relative
    if not path.resolve().is_relative_to(cache):
        raise ValueError(f"Path outside cache: {relative}")
    if path.exists():
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Modified file: {path}. Move it aside before fetching again.")
    elif offline:
        raise FileNotFoundError(f"Missing file: {path}")
    else:
        download(f"{SOURCE}/{FOLDERS[robot]}/{name}", path, expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("robots", nargs="*", metavar="ROBOT", help="fr3, ur5e, go1 (default: all)")
    parser.add_argument("--cache", type=Path, default=Path.home() / ".cache/mrs_models")
    parser.add_argument("--check", action="store_true", help="verify files offline")
    args = parser.parse_args()
    cache = args.cache.expanduser().resolve()
    manifest = MANIFEST.read_text(encoding="utf-8").splitlines()
    robots = args.robots or list(FOLDERS)
    if set(robots).difference(FOLDERS):
        parser.error("Choose one or more of fr3, ur5e, go1, or omit names for all three.")
    with ThreadPoolExecutor(max_workers=6) as pool:
        for robot in robots:
            entries = [line for line in manifest if line.split("  ", 1)[1].startswith(robot + "/")]
            if not entries:
                parser.error(f"No files for {robot} in {MANIFEST}")
            print(f"{robot}: checking {len(entries)} files...", flush=True)
            jobs = [pool.submit(ensure_file, cache, entry, args.check) for entry in entries]
            for entry, job in zip(entries, jobs):
                try:
                    job.result()
                except (ValueError, OSError, http.client.HTTPException) as error:
                    parser.exit(1, f"{entry.split('  ', 1)[1]}: {error}\n")
            print(f"Verified {cache / robot / 'scene.xml'}", flush=True)


if __name__ == "__main__":
    main()
