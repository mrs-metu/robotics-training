#!/usr/bin/env python3
"""Build a portable multi-page course using Pandoc and Python 3.10+."""
import html
from terminal_images import TerminalImages
import os
import re
import shutil
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
REPO = os.environ.get("GITHUB_REPOSITORY", "")
if REPO and not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", REPO):
    raise ValueError("Expected a repository name in owner/project form")
URL = f"https://github.com/{REPO}" if REPO else ""
escape = html.escape


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def page(path):
    if path == Path("README.md"):
        return Path("guide.html")
    if path == Path("modules"):
        return Path("index.html")
    if (ROOT / path).is_dir():
        return page(path / "README.md") if (path / "README.md") in files else path / "index.html"
    if path.name == "README.md":
        return path.with_name("index.html")
    if path.suffix == ".md":
        return path.with_suffix(".html")
    if path.parts[0] == "docs-assets" or path.suffix == ".stl":
        return path
    return Path(str(path).replace(".devcontainer/", "container/").replace(".gitignore", "gitignore").replace(".github/", "github/") + ".html")


def relative(source, target):
    return Path(os.path.relpath(page(target), page(source).parent)).as_posix()


def label(path):
    return escape(titles.get(path, path.name))


def menu(source):
    def item(dest, text=None):
        current = ' aria-current="page"' if dest == source else ""
        return f'<a href="{relative(source, dest)}"{current}>{text or label(dest)}</a>'
    parts = ["""<aside class="side">
        <div class="side-tools">
        <button type="button" class="sidebar-toggle" aria-label="Close sidebar" title="Close sidebar"
                aria-expanded="true" aria-controls="lessons" hidden>
          <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8">
            <rect x="2.5" y="3.5" width="19" height="17" rx="3"/><path d="M9 4v16"/>
            <path d="M5.7 8h.1m-.1 4h.1" stroke-linecap="round"/>
          </svg>
        </button><span class="side-heading">Course contents</span></div>
        <nav id="lessons" aria-label="Lessons" class="contents">""",
             item(Path("README.md"), "How to work")]
    for module, lessons in sequence.items():
        opened = " open" if source == module or source in lessons else ""
        parts += [f"<details{opened}><summary>{label(module)}</summary>", item(module, "Module overview")]
        groups = {}
        for lesson in lessons:
            number = titles[lesson].split(" · ")[0]
            if number.count(".") == 1:
                groups[number] = (lesson, [])
            else:
                groups[number.rsplit(".", 1)[0]][1].append(lesson)
        for number, (lesson, children) in groups.items():
            if not children:
                parts.append(item(lesson))
                continue
            ident = "children-" + number.replace(".", "-")
            parts.append(f'<div class="parent-lesson"><button type="button" hidden '
                         f'aria-controls="{ident}" aria-expanded="true" '
                         f'aria-label="Toggle lessons under {number}"><svg width="14" height="14" '
                         'viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4" '
                         'fill="none" stroke="currentColor" stroke-width="2"/></svg></button>'
                         f'{item(lesson)}</div><div class="sublessons" id="{ident}">')
            parts.extend(item(child) for child in children)
            parts.append("</div>")
        parts.append("</details>")
    parts += [item(Path("examples/README.md")), "</nav></aside>"]
    return "".join(parts)


def pager(source):
    parts = []
    if source in order:
        i = order.index(source)
        for j, text, style in ((i-1, "← Previous", "prev"), (i+1, "Next →", "next")):
            if 0 <= j < len(order):
                dest = order[j]
                parts.append(f'<a class="{style}" href="{relative(source,dest)}"><small>{text}</small>{label(dest)}</a>')
    return '<nav aria-label="Reading order" class="turn">' + "".join(parts) + "</nav>" if parts else ""


def terminal_figure(match, images=None):
    """Render a GitHub-readable console transcript without a copy-all control."""
    raw = html.unescape(match[1])
    line, separator, response = raw.partition("\n")
    prompt, _, command = line.partition(" ")
    if (prompt not in ("$", "PS>") or not command or not separator or
            not response.strip() or re.search(r"^(?:\$|PS>) ", response, re.M)):
        raise ValueError(f"Expected one command and an example result after {line!r}")
    shell = "Bash" if prompt == "$" else "PowerShell"
    if response == "(no output)":
        result = '<p class="quiet">No output. The prompt returns.</p>'
    elif response == "(running silently)":
        result = '<p class="quiet">No text appears. The program is still running. Leave this terminal open.</p>'
    else:
        result = f'<pre><code>{escape(response)}</code></pre>'
    if images:
        picture = images.draw(prompt, command, response)
        result = f'{picture}<div class="accessible-output">{result}</div>'
    return (f'<figure class="terminal" aria-label="{shell} example">'
            f'<div class="entry"><span class="action">Type in {shell}</span>'
            f'<pre data-prompt="{escape(prompt)}"><code>{escape(command)}</code></pre></div>'
            f'<details open><summary>Example result</summary>{result}</details></figure>')


def robot_preview(home=False):
    lesson = ('<a href="modules/04-robotics/01-urdf-tf2-rviz.html">Lesson 4.1 ↗</a>'
              if home else '<span>Tool path</span>')
    return Template(read("site/fr3-preview.html")).substitute(
        root="" if home else "../../", lesson=lesson)


def paired_sources(match):
    """Read the same two files that students run in their checkout."""
    snippets = []
    for path, language in zip(match.groups(), ("python", "cpp")):
        path = Path(path)
        if path not in files or path.parts[0] != "examples":
            raise ValueError(f"Unknown course example {path}")
        snippets.append(f"```{language}\n{read(path).rstrip()}\n```")
    return "\n\n".join(snippets)


def lesson_text(source, body):
    """A plain-text reading view keeps line breaks intact across rich-text apps."""
    def example(match):
        line, _, response = match[1].partition("\n")
        prompt, command = line.split(" ", 1)
        shell = "Bash" if prompt == "$" else "PowerShell"
        return (f"```text\n{shell}\n{command}\n\nExample result\n"
                f"{response.rstrip()}\n```")
    plain = re.sub(r"^```console\n(.*?)^```", example, body, flags=re.M | re.S)
    plain = subprocess.run(
        ["pandoc", "--from=gfm+tex_math_dollars", "--to=plain", "--wrap=none"],
        input=plain, encoding="utf-8", stdout=subprocess.PIPE, check=True).stdout
    target = build / page(source).with_suffix(".txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(plain, encoding="utf-8")


def highlight(body):
    """Use Pandoc’s bundled syntax definitions. Keep the text selectable as written."""
    rendered = subprocess.run(
        ["pandoc", "--from=gfm+tex_math_dollars", "--to=html5", "--mathml", "--wrap=none"],
        input=body, encoding="utf-8", stdout=subprocess.PIPE, check=True).stdout
    # Drop generated line links and wrappers. Preserve spans around syntax tokens.
    rendered = re.sub(r'<div class="sourceCode"[^>]*>\s*<pre[^>]*class="sourceCode (\w+)"[^>]*>'
                      r'<code[^>]*>(.*?)</code></pre>\s*</div>',
                      r'<pre class="\1"><code>\2</code></pre>', rendered, flags=re.S)
    return re.sub(r'<span id="cb\d+-\d+"><a [^>]*></a>(.*?)</span>(?=\n|</code>)',
                  r'\1', rendered)


def source_html(src):
    kind = {".py": "python", ".cpp": "cpp", ".hpp": "cpp", ".urdf": "xml", ".xml": "xml",
            ".sh": "bash", ".bash": "bash", ".yaml": "yaml", ".rviz": "yaml"}.get(src.suffix)
    content = read(src)
    if kind:
        fence = "`" * (1 + max([2] + [len(s) for s in re.findall(r"`+", content)]))
        return highlight(f"{fence}{kind}\n{content.rstrip()}\n{fence}")
    return f"<pre><code>{escape(content)}</code></pre>"


def markdown(source):
    body = read(source)
    if source in order and source.parent.parent == Path("modules"):
        body = re.sub(r'\n---\n+\[Module contents\].*$', '', body.rstrip())
        body = re.sub(r"<!-- compare: (examples/[\w./-]+\.py) \| (examples/[\w./-]+\.cpp) -->",
                      paired_sources, body)
        if "<!-- compare:" in body:
            raise ValueError(f"Malformed comparison in {source}")
        lesson_text(source, body)
    # The transcript parser needs the untouched prompt and result on all Pandoc versions.
    rendered = highlight(re.sub(r"^```console$", "```mrs-console", body, flags=re.M))
    images = TerminalImages(source, build) if source.parent.name == "01-environment" else None

    def local_link(match):
        url = html.unescape(match[1])
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc or not parsed.path:
            return match[0]
        dest = (ROOT / source.parent / unquote(parsed.path)).resolve().relative_to(ROOT)
        link = relative(source, dest)
        if parsed.fragment:
            link += "#" + parsed.fragment
        return 'href="' + escape(link) + '"'

    rendered = re.sub(r'href="([^"]+)"', local_link, rendered)
    def example(match):
        if match[2]:
            return images.reset(match[2]) if images else ""
        return terminal_figure(match, images)
    rendered = re.sub(r'<pre class="mrs-console"><code>(.*?)</code></pre>|'
                      r'<!-- terminal-start: ([^ ]+) -->', example, rendered, flags=re.S)
    # Place matching excerpts in one row without duplicating source text.
    rendered = re.sub(r'(<pre class="python"><code>(?:(?!</code>).)*</code></pre>)\s*'
                      r'(<pre class="cpp"><code>(?:(?!</code>).)*</code></pre>)',
                      r'<div class="code-pair">\1\2</div>', rendered, flags=re.S)
    if source.name == "01a-first-terminal.md" and images:
        illustrated = images.draw("$", "", "(no output)", initial=True)
        rendered = rendered.replace('<pre class="text"><code>ada@laptop:~$</code></pre>', illustrated)
    if source.name == "README.md" and source in sequence:
        rendered = re.sub(r'<tr([^>]*)>\s*<td><a href="[^"]+">\d+\.\d+\.\d+ · ',
                          lambda m: m[0].replace('<tr', '<tr class="sublesson"', 1), rendered)
    if '<!-- fr3-preview -->' in rendered:
        rendered = rendered.replace('<!-- fr3-preview -->', robot_preview())
    if '<!-- practice-folders -->' in rendered:
        rendered = rendered.replace('<!-- practice-folders -->', read("site/folder-practice.html"))
    rendered = re.sub(r'<table(.*?)>', r'<div class="scroll"><table\1>', rendered)
    return rendered.replace('</table>', '</table></div>')


def write(dest, title, main):
    up = "../" * (len(dest.parts) - 1)
    github = f'<a href="{URL}">GitHub ↗</a>' if URL else ""
    path = build / dest
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(frame.substitute(title=title, main=main, root=up, github=github), encoding="utf-8")


def document(source, body):
    edit = ""
    if URL:
        link = URL + "/blob/main/" + source.as_posix()
        edit = f'<a class="source" href="{link}">View source on GitHub ↗</a>'
    heading = "Robotics programming"
    plain = ""
    if source in order:
        dest = page(source).with_suffix(".txt").name
        plain = f'<a class="plain" href="{dest}">Plain text</a>'
    for m, lessons in sequence.items():
        if source in lessons:
            heading = f'<a href="{relative(source,m)}">{label(m)}</a>'
    main = f'''<main class="wrap reading" id="main">{menu(source)}
    <article><div class="lesson-head"><div class="kicker">{heading}</div>{plain}</div>{body}{pager(source)}{edit}</article></main>'''
    write(page(source), label(source), main)


def landing():
    cards = []
    for i, (m, lessons) in enumerate(sequence.items(), 1):
        week = re.search(r'\*\*(Weeks [^*]+)\*\*', read(m))[1]
        title = escape(titles[m].split(" · ", 1)[-1])
        summary = descriptions[m]
        cards.append(f'''<a href="{page(m)}"><div class="unit-meta"><b>{i:02}</b>{week}</div>
        <h3>{title}</h3><p>{summary}</p><span class="go">{len(lessons)} lessons →</span></a>''')
    previews = [
        ("ros2/connected-reader.png", "3.4", "Trace a ROS 2 message"),
        ("simulation/fr3.png", "4.2", "Inspect a Franka FR3"),
        ("simulation/ur5e.png", "4.3", "Move the UR5e shoulder"),
        ("simulation/go1.png", "4.4", "Trace a Go1 leg joint"),
        ("simulation/diff_drive.png", "4.4.1", "Build a two-wheel robot"),
        ("simulation/rviz-fr3.png", "4.1", "Move the FR3 in RViz")]
    gallery = []
    for image, number, caption in previews:
        target = next(p for p in order if titles[p].startswith(number + " ·"))
        gallery.append(f'<a href="{page(target)}"><img src="docs-assets/{image}" alt=""><h3>{number} · {caption} →</h3></a>')
    body = Template(read("site/home.html")).substitute(
        first=page(order[1]), last=page(order[-1]), count=sum(map(len, sequence.values())),
        modules="".join(cards), gallery="".join(gallery), preview=robot_preview(home=True))
    write(Path("index.html"), "Robotics programming", body)


class Verify(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.file = file

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("href", "src"):
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (self.file.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(build) or not target.is_file():
                raise ValueError(f"{self.file.relative_to(build)} links to missing file {value}")


def generate():
    with ZipFile(build / "course.zip", "w", compression=ZIP_DEFLATED) as package:
        for src in sorted(files):
            package.write(ROOT / src, "robotics_tutorials/" + src.as_posix())
    landing()
    for src in sorted(files):
        if src.parts[0] == "docs-assets" or src.suffix == ".stl" or src.as_posix() in ("site/course.css", "site/course.js"):
            (build / src).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / src, build / src)
            if src.suffix == ".stl":
                continue
        if src in titles:
            document(src, markdown(src))
        elif src.parts[0] in ("examples", "robots", "tools", "solutions", ".devcontainer", "site", ".github") or src.name in (".gitignore", "requirements.txt"):
            document(src, f"<h1>{escape(src.name)}</h1><p>{escape(src.as_posix())}</p>{source_html(src)}")
    for directory in {d for p in files if p.parts[0] in ("examples", "robots", "tools", "solutions") for d in p.parents if d.parts}:
        if (directory / "README.md") in files:
            continue
        children = sorted({directory / p.parts[len(directory.parts)] for p in files if directory in p.parents})
        entries = "".join(f'<li><a href="{relative(directory, child)}">{label(child)}</a></li>' for child in children)
        document(directory, f"<h1>{escape(directory.as_posix())}</h1><ul>{entries}</ul>")
    pages = list(build.rglob("*.html"))
    for file in pages:
        Verify(file).feed(file.read_text(encoding="utf-8"))
    print(f"Verified {len(pages)} HTML pages including local navigation, downloads and assets.")


if __name__ == "__main__":
    os.chdir(ROOT)
    if not (ROOT / ".git").exists():
        raise SystemExit("Build from a Git checkout. For an extracted ZIP, see CONTRIBUTING.md.")
    subprocess.run(["python3", "tools/check_course.py"], check=True)
    tracked = subprocess.check_output(["git", "ls-files", "-z"], encoding="utf-8")
    files = {Path(p) for p in tracked.split("\0") if p}
    if any((ROOT / p).is_symlink() or not (ROOT / p).is_file() for p in files):
        raise SystemExit("Use a clean checkout with regular tracked files.")
    titles = {p: read(p).splitlines()[0].lstrip("# ") for p in files
              if p.suffix == ".md" and p.parts[0] != ".github"}
    frame = Template(read("site/frame.html"))
    sequence, descriptions, order = {}, {}, []
    for path, desc in re.findall(r'\]\((modules/[^)]+/README.md)\)\s*\|\s*(.*?)\s*\|', read("README.md")):
        m = Path(path)
        descriptions[m] = escape(desc)
        lessons = [m.parent / name for name in re.findall(r'^\| \[.*?\]\(([^)]+\.md)\)', read(m), re.M)]
        sequence[m] = lessons
        order.extend([m, *lessons])
    moved = Path("modules/01-environment/02e-workspace-links.md")
    if moved in titles and moved not in order:
        titles[moved] = "Workspace links have moved to Module 3"
    if set(order) != {p for p in titles if p.parts[0] == "modules" and p != moved} or len(order) != len(set(order)):
        raise SystemExit("List each module and lesson once in the appropriate README table.")
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        build = Path(tmp)
        generate()
        # Preserve anything else a maintainer may have locally in dist/.
        shutil.copytree(build, OUT, dirs_exist_ok=True)
