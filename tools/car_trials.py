"""Run one offline check on the diff_drive.xml in the current directory."""
import argparse
import math
from pathlib import Path

import mujoco as mj


def dimensions(model):
    data = mj.MjData(model)
    mj.mj_step(model, data, nstep=1000)
    print("q, v, motors", model.nq, model.nv, model.nu)
    print("height in metres", round(float(data.qpos[2]), 4))


def trial(model, left, right):
    # A new state resets the clock and robot before each fixed input.
    data = mj.MjData(model)
    data.actuator("left_drive").ctrl[0] = left
    data.actuator("right_drive").ctrl[0] = right
    mj.mj_step(model, data, nstep=1000)
    x, y, z, qw, qx, qy, qz = data.qpos[:7]
    yaw = math.atan2(2 * (qw * qz + qx * qy), 1 - 2 * (qy * qy + qz * qz))
    vl = data.joint("left_wheel_joint").qvel[0]
    vr = data.joint("right_wheel_joint").qvel[0]
    print(f"({left}, {right}) x={x:.3f} y={y:.3f} yaw={yaw:.3f} wheels=({vl:.3f}, {vr:.3f})")


def clearance(model):
    data = mj.MjData(model)
    mj.mj_forward(model, data)
    print(f"clearance in metres {data.sensor('clearance').data[0]:.4f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=["dimensions", "trials", "wide", "clearance"])
    args = parser.parse_args()
    if not Path("diff_drive.xml").is_file():
        parser.error("Change into the directory containing your diff_drive.xml first.")
    model = mj.MjModel.from_xml_path("diff_drive.xml")
    if args.check == "dimensions":
        dimensions(model)
    elif args.check == "clearance":
        if mj.mj_name2id(model, mj.mjtObj.mjOBJ_SENSOR, "clearance") == -1:
            parser.error("Add the clearance rangefinder from the optional exercise first.")
        clearance(model)
    else:
        if model.nu != 2:
            parser.error("Add the left_drive and right_drive actuators before testing motion.")
        if args.check == "wide":
            pairs = [(-2.4, 2.4), (-3.0, 3.0)]
        else:
            pairs = [(0, 0), (4, 4), (-2.4, 2.4), (1.6, 6.4)]
        for left, right in pairs:
            trial(model, left, right)


if __name__ == "__main__":
    main()
