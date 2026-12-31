"""Single-axis dipole model. Run with the standalone MuJoCo environment."""

import argparse
import math

import mujoco

xml = """
<mujoco>
  <option timestep="0.001" gravity="0 0 0"/>
  <worldbody>
    <body name="rotor">
      <inertial pos="0 0 0" mass="0.02" diaginertia="0.00006 0.00006 0.0001"/>
      <joint name="shaft" type="hinge" axis="0 0 1"/>
      <geom type="box" size="0.05 0.005 0.005"/>
    </body>
  </worldbody>
  <sensor><jointpos name="encoder" joint="shaft"/></sensor>
</mujoco>
"""
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--field", type=float, default=0.01, help="Field strength in tesla")
parser.add_argument("--drag", type=float, default=0.00002, help="Quadratic drag coefficient")
args = parser.parse_args()
if not all(math.isfinite(x) and x >= 0 for x in (args.field, args.drag)):
    parser.error("Field strength and drag must be finite and nonnegative.")

model = mujoco.MjModel.from_xml_string(xml)
data = mujoco.MjData(model)
moment, field, phi = 0.1, args.field, math.pi / 2
drag = args.drag
peak = 0.0
for step in range(1000):
    q, w = data.qpos[0], data.qvel[0]
    magnetic = moment * field * math.sin(phi - q)
    data.qfrc_applied[0] = magnetic - drag * w * abs(w)
    mujoco.mj_step(model, data)
    peak = max(peak, abs(data.qpos[0]))
    if step == 0:
        print("initial acceleration", data.qacc[0])

# Recompute sensor values for the final integrated state.
mujoco.mj_forward(model, data)
print("encoder [rad]", data.sensor("encoder").data[0])
print("peak absolute angle over 1 s [rad]", peak)
