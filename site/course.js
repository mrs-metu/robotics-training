"use strict";
const angle = document.getElementById("angle");
if (angle) {
  // Each tile is rendered at its actual joint position in the FR3 MuJoCo scene.
  const poses = document.querySelector(".fr3-poses");
  const view = document.querySelector(".fr3-view");
  const xyz = document.getElementById("xyz");
  const rad = document.getElementById("rad");
  function drawArm() {
    const degrees = Number(angle.value);
    const frame = degrees / 5;
    const q = degrees * Math.PI / 180;
    const x = (554.499478 * Math.cos(q)).toFixed(1);
    const y = (554.499478 * Math.sin(q)).toFixed(1);
    poses.style.transform = `translate(${-(frame % 5) * 20}%, ${-Math.floor(frame / 5) * 25}%)`;
    rad.textContent = `${degrees}° · ${q.toFixed(3)} rad`;
    xyz.textContent = `x ${x} · y ${y} · z 624.5 mm`;
    angle.setAttribute("aria-valuetext", rad.textContent + ", " + xyz.textContent);
    view.setAttribute("aria-label", "FR3 joint 1 at " + rad.textContent + ". Tool " + xyz.textContent);
    view.setAttribute("role", "img");
  }
  angle.addEventListener("input", drawArm);
  drawArm();
}
for (const pre of document.querySelectorAll("pre")) {
  if (pre.closest(".terminal, .path-lab")) continue;
  const panel = document.createElement("div");
  panel.className = "code";
  const label = document.createElement("div");
  const names = {bash: "Bash file", python: "Python", cpp: "C++", text: "Example", yaml: "YAML", xml: "XML"};
  label.textContent = names[pre.className] || pre.className || "Source";
  pre.before(panel);
  panel.append(label, pre);
}
const topics = document.querySelector(".side");
if (topics) {
  const button = topics.querySelector(".sidebar-toggle");
  const nav = topics.querySelector(".contents");
  const narrow = window.matchMedia("(max-width: 890px)");
  const storageKey = "mrs-course.sidebar";
  function showSidebar(open) {
    button.hidden = false;
    topics.classList.toggle("collapsed", !open);
    nav.hidden = !open;
    button.setAttribute("aria-expanded", String(open));
    button.title = open ? "Close sidebar" : "Open sidebar";
    button.setAttribute("aria-label", button.title);
    if (open) {
      const current = nav.querySelector("[aria-current]");
      if (current && current.offsetTop > nav.clientHeight)
        nav.scrollTop = current.offsetTop - nav.clientHeight / 2;
    }
  }
  function initialSidebar() {
    let closed = false;
    try { closed = localStorage.getItem(storageKey) === "closed"; } catch {}
    showSidebar(!narrow.matches && !closed);
  }
  button.addEventListener("click", () => {
    showSidebar(nav.hidden);
    if (!narrow.matches) {
      try { localStorage.setItem(storageKey, nav.hidden ? "closed" : "open"); } catch {}
    }
  });
  topics.addEventListener("keydown", event => {
    if (event.key === "Escape" && !nav.hidden) {
      button.click();
      button.focus();
    }
  });
  for (const toggle of nav.querySelectorAll(".parent-lesson button")) {
    const children = document.getElementById(toggle.getAttribute("aria-controls"));
    toggle.hidden = false;
    toggle.addEventListener("click", () => {
      children.hidden = !children.hidden;
      toggle.setAttribute("aria-expanded", String(!children.hidden));
    });
  }
  narrow.addEventListener("change", initialSidebar);
  initialSidebar();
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
  if (document.querySelector(".terminal-image")) {
    const text = document.createElement("button");
    text.type = "button";
    text.className = "practice-toggle";
    text.textContent = "Text results";
    text.addEventListener("click", () => {
      const plain = document.querySelector("article").classList.toggle("text-results");
      text.textContent = plain ? "Terminal images" : "Text results";
    });
    control.after(text);
  }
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
