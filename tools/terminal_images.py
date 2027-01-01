"""Draw the example terminal windows for Module 1 from its console transcripts."""
from html import escape
from pathlib import PurePosixPath
import posixpath


class TerminalImages:
    """Follow the lesson's example shell, without executing any input."""

    def __init__(self, source, build):
        self.source = source
        self.build = build
        self.count = 0
        self.cwd = "~"
        self.environment = ""

    def reset(self, path):
        self.cwd = path
        self.environment = ""
        return ""

    def prompt(self, shell, container):
        if shell == "PS>":
            return [(r"PS C:\Users\Ada> ", "#9cdaff")]
        name = "vscode@ubuntu" if container else "ada@laptop"
        return [(self.environment, "#f6ce8b"), (name, "#91e36f"), (":", "#ffffff"),
                (self.cwd, "#85bdff"), ("$ ", "#ffffff")]

    def draw(self, shell, command, response, initial=False):
        self.count += 1
        container = self.source.name.startswith("02a-") and (
            command == "whoami" or command.startswith("readlink "))
        start = self.prompt(shell, container)
        if command.startswith("cd ") and not response.startswith("bash:"):
            path = command[3:]
            if path == "-":
                self.cwd = response.replace("/home/ada", "~")
            elif path.startswith(("~", "/")):
                self.cwd = path
            else:
                self.cwd = posixpath.normpath(posixpath.join(self.cwd, path))
        if command == "source .venv/bin/activate":
            self.environment = "(.venv) "
        if command == "deactivate":
            self.environment = ""
        if command == "pwd" and response != self.cwd.replace("~", "/home/ada", 1):
            raise ValueError(f"{self.source} command {self.count}: example pwd disagrees with {self.cwd}")
        running = response == "(running silently)" or command.startswith("ros2 run demo_nodes_") or command == "rviz2"
        rows = [start + [(command, "#ffffff")]]
        if response not in {"(no output)", "(running silently)"}:
            for line in response.splitlines():
                rows.append([(line, "#f1eaf1" if line != "…" else "#d5bacc")])
        if not running:
            rows.append(self.prompt(shell, container) + [("█", "#fcf7ff")])
        if initial:
            rows = [rows[-1]]
        title = "Windows PowerShell" if shell == "PS>" else "Terminal"
        directory = PurePosixPath("terminal") / self.source.stem
        (self.build / directory).mkdir(exist_ok=True, parents=True)
        for columns in (80, 40):
            filename = directory / f"{self.count:02}-{columns}.svg"
            (self.build / filename).write_text(window(title, rows, columns), encoding="utf-8")
        base = f"../../{directory}/{self.count:02}"
        hint = "Program still running" if running else "Prompt returns"
        if initial:
            hint = "The prompt reads ada@laptop:~$ followed by the cursor"
        return (f'<picture><source media="(max-width: 620px)" srcset="{base}-40.svg">'
                f'<img class="terminal-image" src="{base}-80.svg" loading="lazy" '
                f'alt="{title} example. {hint}."/></picture>')


def window(title, rows, columns):
    """A fixed grid preserves indentation, blank output lines and terminal wrapping."""
    width = columns * 10 + 36
    dark = "#101b30" if title == "Windows PowerShell" else "#300a24"
    lines = []
    for row in rows:
        x = 0
        lines.append([])
        for text, color in row:
            text = text.expandtabs(8)
            while text:
                if x == columns:
                    x = 0
                    lines.append([])
                part, text = text[:columns-x], text[columns-x:]
                lines[-1].append(f'<tspan fill="{color}" x="{18+10*x}">{escape(part)}</tspan>')
                x += len(part)
    height = 65 + 23 * len(lines)
    body = "".join(f'<text y="{64+i*23}">{"".join(line)}</text>' for i, line in enumerate(lines))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
<rect width="100%" height="100%" fill="{dark}"/>
<rect width="100%" height="34" fill="#343336"/>
<g fill="#f9f9fa" font-family="system-ui,sans-serif" font-size="14">
 <text x="18" y="22" font-family="monospace">&gt;_</text>
 <text x="{width/2}" y="22" text-anchor="middle" font-weight="600">{title}</text>
 <text x="{width-84}" y="22">−</text><text x="{width-56}" y="22">□</text>
 <circle cx="{width-19}" cy="17" r="10" fill="#525154"/>
 <text x="{width-19}" y="22" text-anchor="middle">×</text>
</g>
<g xml:space="preserve" font-family="'DejaVu Sans Mono','Liberation Mono',monospace" font-size="16.3">{body}</g>
</svg>"""
