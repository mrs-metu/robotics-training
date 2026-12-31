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
  const panel = document.createElement("div");
  panel.className = "code";
  const label = document.createElement("div");
  const copy = document.createElement("button");
  copy.type = "button";
  copy.textContent = "Copy";
  copy.setAttribute("aria-label", "Copy code");
  label.textContent = pre.className || "Code";
  label.append(copy);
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
