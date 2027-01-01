"""Advance the supplied two-wheel robot one step, without a window or controller."""
from pathlib import Path

import mujoco


scene = Path(__file__).resolve().parents[1] / "robots/mrs_models/diff_drive.xml"
model = mujoco.MjModel.from_xml_path(str(scene))
state = mujoco.MjData(model)
mujoco.mj_step(model, state)
if model.nu != 2 or state.time <= 0:
    raise RuntimeError("Expected two actuators and a positive simulation time")
print(f"MuJoCo {mujoco.__version__}")
print(f"{model.nu} actuators")
print(f"Elapsed simulation time: {state.time} s")
