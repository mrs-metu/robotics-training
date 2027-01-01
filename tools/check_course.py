#!/usr/bin/env python3
"""Check local course links, lesson indexes and source syntax without running examples."""
import ast
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {'.git', '.venv', 'build', 'install', 'log', 'runs', 'practice',
           'dist', '__pycache__', '.pytest_cache'}


def local_files():
    for path in ROOT.rglob('*'):
        parts = path.relative_to(ROOT).parts
        if any(part in IGNORED or part.endswith('.egg-info') for part in parts):
            continue
        if path.is_file():
            yield path


def links(path):
    text = path.read_text(encoding='utf-8')
    text = re.sub(r'^```.*?^```', '', text, flags=re.M | re.S)
    for url in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', text):
        parsed = urlsplit(url)
        if not parsed.scheme and not parsed.netloc and parsed.path:
            yield (path.parent / unquote(parsed.path)).resolve()


def main():
    failures = []
    checked = 0
    for path in local_files():
        try:
            if path.suffix == '.md':
                for dest in links(path):
                    checked += 1
                    if not dest.is_relative_to(ROOT) or not dest.exists():
                        failures.append(f'{path.relative_to(ROOT)} links to missing or external path {dest}')
            elif path.suffix == '.py':
                ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
            elif path.suffix in {'.xml', '.urdf'}:
                ElementTree.parse(path)
            elif path.suffix == '.json':
                json.loads(path.read_text(encoding='utf-8'))
        except (ValueError, SyntaxError, ElementTree.ParseError) as exc:
            failures.append(f'{path.relative_to(ROOT)} — {exc}')
    home = set(links(ROOT / 'README.md'))
    modules = sorted(p for p in (ROOT / 'modules').iterdir() if p.is_dir() and not p.name.startswith('.'))
    lessons = 0
    commands = 0
    for module in modules:
        index = module / 'README.md'
        if not index.is_file() or index not in home:
            failures.append(f'Add {index.relative_to(ROOT)} and link it from the course overview.')
            continue
        listed = set(links(index))
        for lesson in module.glob('*.md'):
            if lesson == index:
                continue
            lessons += 1
            body = lesson.read_text(encoding="utf-8")
            for block in re.findall(r"^```console\n(.*?)^```", body, re.M | re.S):
                commands += 1
                line, _, answer = block.partition("\n")
                shell, _, command = line.partition(" ")
                if (shell not in {"$", "PS>"} or not command.strip() or not answer.strip()
                        or re.search(r"^(?:\$|PS>) ", answer, re.M)):
                    failures.append(f"{lesson.name} needs one command and a result near {line}")
                elif shell == "$":
                    check = subprocess.run(["bash", "--noprofile", "--norc", "-n"],
                                           input=command, text=True, capture_output=True)
                    if check.returncode:
                        failures.append(f"{lesson.name} {line} — {check.stderr.strip()}")
            if lesson not in listed:
                failures.append(f'{lesson.name} is missing from {index.relative_to(ROOT)}')
    if failures:
        print(*failures, sep='\n', file=sys.stderr)
        return 1
    print(f'OK · {len(modules)} modules · {lessons} lessons · {commands} command examples · {checked} local links')
    return 0


if __name__ == '__main__':
    sys.exit(main())
