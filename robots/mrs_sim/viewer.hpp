#pragma once

#define GLFW_INCLUDE_NONE
#include <GLFW/glfw3.h>
#include "plant.hpp"

// GLFW stays on the main thread. Its mjData is a read-only copy of robot motion.
class Viewer {
  const mjModel* m_;
  GLFWwindow* window_;
  std::unique_ptr<mjData, decltype(&mj_deleteData)> display_{nullptr, mj_deleteData};
  mjvScene scene_{};
  mjvCamera camera_{};
  mjvOption options_{};
  mjrContext context_{};

 public:
  explicit Viewer(const mjModel* model) : m_(model) {
    if (!glfwInit()) throw std::runtime_error("GLFW unavailable. Try viewer:=false");
    window_ = glfwCreateWindow(1000, 680, "MRS | MuJoCo", nullptr, nullptr);
    if (!window_) { glfwTerminate(); throw std::runtime_error("No OpenGL window"); }
    glfwMakeContextCurrent(window_);
    glfwSwapInterval(1);
    display_.reset(mj_makeData(m_));
    mjv_defaultFreeCamera(m_, &camera_);
    mjv_defaultOption(&options_);
    mjv_defaultScene(&scene_);
    mjv_makeScene(m_, &scene_, 2000);
    mjr_defaultContext(&context_);
    mjr_makeContext(m_, &context_, mjFONTSCALE_150);
  }

  bool draw(const Values& qpos) {
    std::copy(qpos.begin(), qpos.end(), display_->qpos);
    // Follow a mobile base in plan view, leaving the camera height fixed.
    if (m_->njnt && m_->jnt_type[0] == mjJNT_FREE) {
      camera_.lookat[0] = qpos[0];
      camera_.lookat[1] = qpos[1];
    }
    mj_forward(m_, display_.get());
    mjrRect area{};
    glfwGetFramebufferSize(window_, &area.width, &area.height);
    mjv_updateScene(m_, display_.get(), &options_, nullptr, &camera_, mjCAT_ALL, &scene_);
    mjr_render(area, &scene_, &context_);
    glfwSwapBuffers(window_);
    glfwPollEvents();
    return !glfwWindowShouldClose(window_);
  }

  ~Viewer() {
    mjr_freeContext(&context_);
    mjv_freeScene(&scene_);
    glfwDestroyWindow(window_);
    glfwTerminate();
  }
};
