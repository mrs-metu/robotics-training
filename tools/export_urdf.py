#!/usr/bin/env python3
"""Maintainers only. Regenerate the three course URDFs from a verified Menagerie cache.

Run fetch_models.py --check first. The exporter uses MuJoCo 3.3.7, NumPy,
SciPy, PyYAML and VTK 9.3.1. No conversion tools are needed by ROS or RViz.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import warnings
import xml.etree.ElementTree as ET

import mujoco as mj
import numpy as np
from scipy.spatial.transform import Rotation
import vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
import yaml

MODELS = Path(__file__).resolve().parents[1] / "robots/mrs_models"
G = mj.mjtGeom
add = ET.SubElement


def num(x):
    return f"{x:.15g}" if abs(x) > 1e-12 else "0"


def vec(values):
    return " ".join(map(num, values))


def rot(quaternion):
    return Rotation.from_quat(np.roll(quaternion, -1))


def origin(node, xyz, rotation):
    # At a pitch of ±π/2 SciPy fixes the redundant third angle to zero.
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Gimbal lock detected.*")
        angles = rotation.as_euler("xyz")
    add(node, "origin", xyz=vec(xyz), rpy=vec(angles))


def save_stl(model, ids, path):
    """Restore the imported mesh coordinates after MuJoCo's principal-axis alignment."""
    points, faces, offset = [], [], 0
    for i in sorted(ids):
        v, f = model.mesh_vertadr[i], model.mesh_faceadr[i]
        vertices = model.mesh_vert[v:v + model.mesh_vertnum[i]]
        triangles = model.mesh_face[f:f + model.mesh_facenum[i]]
        points.append(rot(model.mesh_quat[i]).apply(vertices) + model.mesh_pos[i])
        faces.append(triangles + offset)
        offset += len(vertices)

    # Weld shared edges across OBJ normal seams before reducing the triangle count.
    xyz, index = np.unique(np.vstack(points).astype(np.float32), axis=0, return_inverse=True)
    tris = index.ravel()[np.vstack(faces)]
    x, y, z = xyz[tris].transpose(1, 0, 2)
    tris = tris[np.linalg.norm(np.cross(y - x, z - x), axis=1) > 1e-15]
    vertices = vtk.vtkPoints()
    vertices.SetData(numpy_to_vtk(xyz, deep=True))
    cells = vtk.vtkCellArray()
    cells.SetData(3, numpy_to_vtkIdTypeArray(tris.ravel(), deep=True))
    mesh = vtk.vtkPolyData()
    mesh.SetPoints(vertices)
    mesh.SetPolys(cells)
    if len(tris) > 3000:
        reducer = vtk.vtkQuadricDecimation()
        reducer.SetInputData(mesh)
        reducer.SetTargetReduction(0.53)
        reducer.Update()
        mesh = reducer.GetOutput()
    path.parent.mkdir(exist_ok=True, parents=True)
    writer = vtk.vtkSTLWriter()
    writer.SetHeader("MRS conversion of Menagerie geometry. See MODEL_LICENSES.txt")
    writer.SetFileTypeToBinary()
    writer.SetFileName(str(path))
    writer.SetInputData(mesh)
    if not writer.Write() or not path.exists():
        raise OSError(path)


def connect(root, parent, child, xyz, rotation, joint=None):
    name = joint.name if joint is not None else child + "_fixed"
    node = add(root, "joint", name=name, type="revolute" if joint is not None else "fixed")
    add(node, "parent", link=parent)
    add(node, "child", link=child)
    origin(node, xyz, rotation)
    return node


def inertia(link, body):
    if body.mass.item() <= 0:
        return
    node = add(link, "inertial")
    origin(node, body.ipos, rot(body.iquat))
    add(node, "mass", value=num(body.mass.item()))
    x, y, z = map(num, body.inertia)
    add(node, "inertia", ixx=x, ixy="0", ixz="0", iyy=y, iyz="0", izz=z)


def collision(link, geom):
    """URDF expresses a capsule as a cylinder with a sphere at each end."""
    kind = geom.type.item()
    r, h, _ = geom.size
    R = rot(geom.quat)

    def shape(name, xyz, **attributes):
        node = add(link, "collision")
        origin(node, xyz, R if name != "sphere" else Rotation.identity())
        add(add(node, "geometry"), name, **attributes)

    if kind == G.mjGEOM_BOX:
        shape("box", geom.pos, size=vec(2 * geom.size))
    elif kind == G.mjGEOM_SPHERE:
        shape("sphere", geom.pos, radius=num(r))
    elif kind in (G.mjGEOM_CYLINDER, G.mjGEOM_CAPSULE):
        shape("cylinder", geom.pos, radius=num(r), length=num(2 * h))
        if kind == G.mjGEOM_CAPSULE:
            for z in (-h, h):
                shape("sphere", geom.pos + R.apply([0, 0, z]), radius=num(r))
    else:
        raise ValueError(f"Unsupported primitive {kind}")


def separate_materials(root):
    # RViz can reuse the first material across a link's STL visuals. Leave
    # the housing on the physical link and attach each trim color rigidly.
    priority = {"white": 4, "linkgray": 4, "urblue": 3, "jointgray": 2}
    extra = []
    for link in root.findall("link"):
        parts = link.findall("visual")
        if len(parts) < 2:
            continue
        main = max(parts, key=lambda v: priority.get(v.find("material").get("name"), 1))
        for visual in parts:
            if visual is not main:
                link.remove(visual)
                extra.append((link.get("name"), visual))
    if extra:
        root.append(ET.Comment(" Fixed cosmetic parts below keep separate STL colors visible in RViz. "))
    for parent, visual in extra:
        child = parent + "_" + visual.find("material").get("name")
        add(root, "link", name=child).append(visual)
        connect(root, parent, child, [0, 0, 0], Rotation.identity())


def geometry(model, robot, link, body, meshes):
    used = set()
    for i in range(body.geomadr.item(), body.geomadr.item() + body.geomnum.item()):
        g = model.geom(i)
        if g.type.item() != G.mjGEOM_MESH:
            collision(link, g)
            continue
        mesh = g.dataid.item()
        visual = g.group.item() == 2
        name = model.mesh(mesh).name
        if visual:
            color = model.mat(g.matid.item()).name
            if robot != "go1":  # Merge parts of the same material within each arm link.
                name = f"{body.name}_{color}"
        meshes[name].add(mesh)
        # Only Go1 uses rotated instances of the same STL on different links.
        R = rot(g.quat) * rot(model.mesh_quat[mesh]).inv()
        xyz = g.pos - R.apply(model.mesh_pos[mesh])
        if name in used:
            assert R.magnitude() < 1e-10 and np.linalg.norm(xyz) < 1e-10
            continue
        used.add(name)
        node = add(link, "visual" if visual else "collision")
        if R.magnitude() > 1e-10 or np.linalg.norm(xyz) > 1e-10:
            origin(node, xyz, R)
        path = f"package://mrs_models/meshes/{robot}/{name}.stl"
        add(add(node, "geometry"), "mesh", filename=path)
        if visual:
            add(node, "material", name=color)


def export(cache, robot):
    model = mj.MjModel.from_xml_path(str(cache / robot / "scene.xml"))
    config = yaml.safe_load((MODELS / f"{robot}.yaml").read_text())
    root = ET.Element("robot", name=robot)
    root.append(ET.Comment(" Adapted from MuJoCo Menagerie. See MODEL_LICENSES.txt for sources and changes. "))
    root.append(ET.Comment(" Motion limits follow the course commands. The reference speed is in rad/s. "))
    meshes = defaultdict(set)
    for i in sorted(set(model.geom_matid[model.geom_group == 2])):
        mat = model.mat(i)
        add(add(root, "material", name=mat.name), "color", rgba=vec(mat.rgba.astype(float).round(6)))
    if robot != "go1":
        add(add(root, "material", name="marker"), "color", rgba="1 0.36 0.02 1")
        add(root, "link", name="base_link")
    for i in range(1, model.nbody):
        body = model.body(i)
        link = add(root, "link", name=body.name)
        floating = body.name == "trunk"
        if floating:
            # KDL ignores inertias on tree roots. Keep the simulation's world → trunk TF.
            root.append(ET.Comment(" This fixed link carries the trunk inertia for KDL. "))
            inertia(add(root, "link", name="trunk_inertia"), body)
            connect(root, "trunk", "trunk_inertia", [0, 0, 0], Rotation.identity())
        else:
            inertia(link, body)
        geometry(model, robot, link, body, meshes)
        if floating:
            continue
        parent = model.body(model.body_parentid[i]).name if model.body_parentid[i] else "base_link"
        joint = model.joint(model.body_jntadr[i]) if model.body_jntnum[i] else None
        node = connect(root, parent, body.name, body.pos, rot(body.quat), joint)
        if joint is not None:
            assert np.allclose(joint.pos, 0) and model.body_jntnum[i] == 1
            k = config["joints"].index(joint.name)
            assert model.actuator_trnid[k, 0] == joint.id
            lower, upper = model.actuator_ctrlrange[k]
            add(node, "axis", xyz=vec(joint.axis))
            add(node, "limit", lower=num(lower), upper=num(upper),
                effort=num(model.actuator_forcerange[k, 1]), velocity=num(config["speed"]))
            dof = model.jnt_dofadr[joint.id]
            add(node, "dynamics", damping=num(model.dof_damping[dof]),
                friction=num(model.dof_frictionloss[dof]))
    for i in range(model.nsite):
        site = model.site(i)
        link = add(root, "link", name=site.name)
        if site.name == "attachment_site":
            marker = add(link, "visual")
            add(add(marker, "geometry"), "sphere", radius="0.016")
            add(marker, "material", name="marker")
        connect(root, model.body(model.site_bodyid[i]).name, site.name, site.pos, rot(site.quat))
    separate_materials(root)
    for name, ids in meshes.items():
        save_stl(model, ids, MODELS / "meshes" / robot / f"{name}.stl")
    ET.indent(root, space="  ")
    output = '<?xml version="1.0"?>\n' + ET.tostring(root, encoding="unicode") + "\n"
    (MODELS / f"{robot}.urdf").write_text(output, encoding="utf-8")
    print(f"{robot} · {len(meshes)} meshes", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path.home() / ".cache/mrs_models")
    args = parser.parse_args()
    for robot in ("fr3", "ur5e", "go1"):
        export(args.cache.expanduser().resolve(), robot)
