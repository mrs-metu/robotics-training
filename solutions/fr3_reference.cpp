// A finite simulation experiment for a reset FR3. No physics library is linked.
#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/joint_state.hpp>
#include <algorithm>
#include <chrono>
#include <cmath>
#include <thread>

using State = sensor_msgs::msg::JointState;
using Clock = std::chrono::steady_clock;
using namespace std::chrono_literals;

class Experiment : public rclcpp::Node {
  State command_;
  rclcpp::Publisher<State>::SharedPtr output_;
  rclcpp::Subscription<State>::SharedPtr feedback_;
  Clock::time_point last_{};
  double angle_ = 0.;
  bool returning_ = false;

 public:
  Experiment() : Node("fr3_reference", "/fr3") {
    command_.position = {0., 0., 0., -1.57079, 0., 1.57079, -0.7853};
    for (int i = 1; i <= 7; ++i) command_.name.push_back("fr3_joint" + std::to_string(i));
    output_ = create_publisher<State>("command", 1);
    feedback_ = create_subscription<State>("joint_states", 1, [this](State::ConstSharedPtr s) {
      if (s->name.size() != 7 || s->position.size() != 7) return;
      for (size_t i = 0; i < 7; ++i) {
        auto it = std::find(s->name.begin(), s->name.end(), command_.name[i]);
        if (it == s->name.end()) return;
        const double q = s->position[it - s->name.begin()];
        if (!std::isfinite(q) || std::abs(q - command_.position[i]) > 0.2) return;
        if (i == 0) angle_ = q;
      }
      last_ = Clock::now();
    });
  }

  bool advance() {
    if (Clock::now() - last_ > 100ms || count_publishers("command") != 1 ||
        count_publishers("joint_states") != 1 || !count_publishers("command_fresh")) return false;
    const double goal = returning_ ? 0. : 0.05;
    auto& q = command_.position.front();
    q += std::clamp(goal - q, -0.001, 0.001);
    command_.header.stamp = now();
    output_->publish(command_);
    if (std::abs(q - goal) < 1e-8 && std::abs(angle_ - goal) < 0.003) {
      RCLCPP_INFO(get_logger(), "Goal %.3f rad, measured %.4f rad", goal, angle_);
      if (returning_) return true;
      returning_ = true;
    }
    return false;
  }
};

int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  auto node = std::make_shared<Experiment>();
  auto deadline = Clock::now() + 12s;
  bool done = false;
  while (rclcpp::ok() && Clock::now() < deadline) {
    rclcpp::spin_some(node);
    if (node->advance()) { done = true; break; }
    std::this_thread::sleep_for(5ms);
  }
  if (!done) RCLCPP_ERROR(node->get_logger(), "Check the reset FR3 simulation and command ownership");
  rclcpp::shutdown();
  return done ? 0 : 1;
}
