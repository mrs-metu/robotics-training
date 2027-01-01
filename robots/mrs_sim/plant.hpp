#pragma once

#include <mujoco/mujoco.h>

#include <algorithm>
#include <cmath>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

using Values = std::vector<double>;
using Names = std::vector<std::string>;

// This is the device boundary. Actuators, contacts and sensors belong here.
// The caller passes setpoints. No task, trajectory or robot kinematics enter step().
class Plant {
  struct Port { int actuator, qpos, dof; };
  std::unique_ptr<mjModel, decltype(&mj_deleteModel)> model_{nullptr, mj_deleteModel};
  std::unique_ptr<mjData, decltype(&mj_deleteData)> data_{nullptr, mj_deleteData};
  std::vector<Port> ports_;
  int root_ = -1;

 public:
  struct Sample {
    Values q, dq, effort;
    double xyz[3]{}, wxyz[4]{};
    Values render_qpos;
  };

  Plant(const std::string& file, const Names& joints, const Names& motors,
        const std::string& key, const std::string& body) {
    char error[2048]{};
    model_.reset(mj_loadXML(file.c_str(), nullptr, error, sizeof(error)));
    if (!model_) throw std::runtime_error(file + ": " + error);
    auto* m = model_.get();
    data_.reset(mj_makeData(m));
    if (!data_) throw std::runtime_error("Cannot allocate mjData");
    root_ = mj_name2id(m, mjOBJ_BODY, body.c_str());
    if (root_ < 0 || joints.empty() || joints.size() != motors.size() ||
        int(joints.size()) != m->nu) throw std::runtime_error("Check model body and port count");
    std::vector<bool> used(m->nu), seen(m->njnt);
    for (size_t i = 0; i < motors.size(); ++i) {
      int a = mj_name2id(m, mjOBJ_ACTUATOR, motors[i].c_str());
      int j = mj_name2id(m, mjOBJ_JOINT, joints[i].c_str());
      if (a < 0 || j < 0 || used[a] || seen[j] || m->actuator_trntype[a] != mjTRN_JOINT ||
          m->actuator_trnid[2*a] != j || m->jnt_type[j] != mjJNT_HINGE ||
          !m->actuator_ctrllimited[a]) throw std::runtime_error("Invalid device port " + joints[i]);
      used[a] = seen[j] = true;
      ports_.push_back({a, m->jnt_qposadr[j], m->jnt_dofadr[j]});
    }
    if (!key.empty()) {
      int id = mj_name2id(m, mjOBJ_KEY, key.c_str());
      if (id < 0) throw std::runtime_error("Unknown reset keyframe " + key);
      mj_resetDataKeyframe(m, data_.get(), id);
    }
    mj_forward(m, data_.get());
  }

  const mjModel* model() const { return model_.get(); }

  bool valid(size_t i, double x) const {
    auto range = model_->actuator_ctrlrange + 2*ports_.at(i).actuator;
    return std::isfinite(x) && x >= range[0]-1e-10 && x <= range[1]+1e-10;
  }

  void step(const Values& command) {
    if (!command.empty()) {
      for (size_t i = 0; i < ports_.size(); ++i)
        data_->ctrl[ports_[i].actuator] = command.at(i);
    }
    mj_step(model(), data_.get());
  }

  void read(Sample& out, bool render) {
    // Recompute Cartesian poses and actuator forces for the current joint state.
    mj_forward(model(), data_.get());
    auto* d = data_.get();
    out.q.resize(ports_.size());
    out.dq.resize(ports_.size());
    out.effort.resize(ports_.size());
    for (size_t i = 0; i < ports_.size(); ++i) {
      out.q[i] = d->qpos[ports_[i].qpos];
      out.dq[i] = d->qvel[ports_[i].dof];
      out.effort[i] = d->qfrc_actuator[ports_[i].dof];
    }
    std::copy_n(d->xpos + 3*root_, 3, out.xyz);
    std::copy_n(d->xquat + 4*root_, 4, out.wxyz);
    if (render) out.render_qpos.assign(d->qpos, d->qpos + model_->nq);
  }
};
