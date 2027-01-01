"use strict";
const angle = document.getElementById("angle");
if (angle) {
  const label = id => document.getElementById(id);
  function drawArm() {
    const q = Number(angle.value) / 1000;
    const x = 200 * Math.cos(q), y = 200 * Math.sin(q);
    const u = 106 + .72 * x, v = 162 - .72 * y;
    label("px").textContent = x.toFixed(1);
    label("py").textContent = y.toFixed(1);
    label("projection").setAttribute("d", `M106 ${v} H${u} V162`);
    label("joint").setAttribute("transform", `translate(106,162) rotate(${-q * 180 / Math.PI})`);
    label("rad").textContent = (q > 0 ? "+" : "") + q.toFixed(3) + " rad";
    angle.setAttribute("aria-valuetext", label("rad").textContent);
  }
  angle.addEventListener("input", drawArm);
  drawArm();
}
for (const pre of document.querySelectorAll("pre")) {
  if (pre.closest(".terminal, .path-lab")) continue;
  const panel = document.createElement("div");
  panel.className = "code";
  const label = document.createElement("div");
  const copy = document.createElement("button");
  copy.type = "button";
  copy.textContent = "Copy";
  copy.setAttribute("aria-label", "Copy code");
  const labelMap = { "bash": "Bash file", "python": "Python", "cpp": "C++", "text": "Example", "yaml": "YAML", "xml": "XML" };
  label.textContent = labelMap[pre.className] || pre.className || "Code";
  if (!pre.classList.contains("text")) label.append(copy);
  pre.before(panel);
  panel.append(label, pre);
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(pre.innerText);
      copy.textContent = "Copied";
    } catch {
      const sel = window.getSelection();
      sel.selectAllChildren(pre);
      copy.textContent = "Selected · Ctrl/Cmd+C";
    }
    setTimeout(() => { copy.textContent = "Copy"; }, 2200);
  });
}
const topics = document.querySelector(".side");
if (topics) {
  const menu = topics.querySelector("button");
  topics.classList.add("collapsed");
  menu.setAttribute("aria-expanded", "false");
  menu.addEventListener("click", () => {
    menu.setAttribute("aria-expanded", String(!topics.classList.toggle("collapsed")));
  });
}

// Examples start open for first-time readers. Learners can hide results to practise.
const transcripts = [...document.querySelectorAll(".terminal details")];
if (transcripts.length > 1) {
  const control = document.createElement("button");
  control.type = "button";
  control.className = "practice-toggle";
  const sync = () => {
    const anyOpen = transcripts.some(item => item.open);
    control.textContent = anyOpen ? "Hide all example results" : "Show all example results";
  };
  control.addEventListener("click", () => {
    const reveal = !transcripts.some(item => item.open);
    for (const item of transcripts) item.open = reveal;
    sync();
  });
  for (const item of transcripts) item.addEventListener("toggle", sync);
  sync();
  const intro = document.querySelector("article > p");
  if (intro) intro.after(control);
}

// This is a small folder model. No input reaches a real shell.
const lab = document.querySelector(".path-lab");
if (lab) {
  lab.hidden = false;
  const base = "/home/ada/mrs-practice";
  let current = base + "/readings";
  const children = {
    "/home/ada": ["mrs-practice"],
    [base]: ["plots", "readings"],
    [base + "/plots"]: [],
    [base + "/readings"]: []
  };
  function run(command) {
    let message = "";
    if (command === "Reset") {
      current = base + "/readings";
      command = "pwd";
    }
    if (command === "pwd") message = current;
    if (command === "ls") message = children[current].join("  ") || "(empty folder)";
    if (command.startsWith("cd ")) {
      const target = command.slice(3);
      let path = current;
      for (const part of target.split("/")) {
        path = part === ".." ? path.slice(0, path.lastIndexOf("/")) : path + "/" + part;
      }
      if (!path.startsWith("/home/ada")) {
        message = "This is outside the practice area. Press Reset to start again.";
      } else if (Object.hasOwn(children, path)) {
        current = path;
        message = "No output. The prompt returns.";
      } else message = "bash: cd: " + target + ": No such file or directory";
    }
    for (const cell of lab.querySelectorAll(".folder-map > div")) {
      const path = cell.dataset.dir || "ada";
      const active = path === current.split("/").at(-1);
      cell.classList.toggle("here", active);
      const role = cell.querySelector("span");
      if (!role.dataset.initial) role.dataset.initial = role.textContent;
      role.textContent = active ? "You are here" : role.dataset.initial;
    }
    lab.querySelector("output").textContent = "$ " + command + "\n" + message + "\nCurrent folder  " + current;
  }
  for (const button of lab.querySelectorAll("button"))
    button.addEventListener("click", () => run(button.textContent));
  run("pwd");
}
