#include "policy.hpp"

#include <geometry_msgs/msg/twist.hpp>
#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/joint_state.hpp>
#include <chrono>
#include <mutex>
#include <thread>
#include <atomic>
#include <set>

using JointState = sensor_msgs::msg::JointState;
using Twist = geometry_msgs::msg::Twist;
using Names = std::vector<std::string>;
using Clock = std::chrono::steady_clock;
using namespace std::chrono_literals;

// The ROS executor receives packets. A second thread owns the control law.
// Both communicate through short, mutex-protected copies of complete snapshots.
class ControllerFrame : public rclcpp::Node {
  Names names_;
  bool wheels_;
  Values lower_, upper_;
  std::unique_ptr<ControlLaw> law_;
  rclcpp::Subscription<JointState>::SharedPtr states_, targets_;
  rclcpp::Subscription<Twist>::SharedPtr twists_;
  rclcpp::Publisher<JointState>::SharedPtr output_;
  std::mutex mutex_;
  Values positions_;
  Request request_;
  Clock::time_point state_time_{}, twist_time_{};
  std::atomic<bool> running_{true};
  std::thread worker_;

 public:
  ControllerFrame() : Node("controller") {
    names_ = declare_parameter<Names>("joints", Names{});
    lower_ = declare_parameter<Values>("lower", Values{});
    upper_ = declare_parameter<Values>("upper", Values{});
    const auto n = names_.size();
    if (!n || lower_.size() != n || upper_.size() != n ||
        std::set<std::string>(names_.begin(), names_.end()).size() != n)
      throw std::invalid_argument("Check joint names and limits");
    for (size_t i = 0; i < n; ++i)
      if (!std::isfinite(lower_[i]) || !std::isfinite(upper_[i]) || lower_[i] >= upper_[i])
        throw std::invalid_argument("Invalid range for " + names_[i]);
    const auto mode = declare_parameter("mode", std::string("position"));
    wheels_ = mode == "velocity";
    if (wheels_) {
      if (n != 2 || lower_[0] != -upper_[0] || lower_[1] != -upper_[0] || upper_[1] != upper_[0])
        throw std::invalid_argument("Expected two symmetric wheel limits");
      law_ = std::make_unique<DifferentialDrive>(
          declare_parameter("wheel_radius", 0.05), declare_parameter("track", 0.24), upper_[0]);
      twists_ = create_subscription<Twist>("cmd_vel", 1, [this](Twist::ConstSharedPtr msg) {
        if (!std::isfinite(msg->linear.x) || !std::isfinite(msg->angular.z)) return;
        std::lock_guard<std::mutex> lock(mutex_);
        request_.forward = msg->linear.x;
        request_.yaw_rate = msg->angular.z;
        twist_time_ = Clock::now();
      });
    } else {
      if (mode != "position") throw std::invalid_argument("Unsupported command mode");
      request_.target = declare_parameter<Values>("home", Values{});
      if (request_.target.size() != n) throw std::invalid_argument("Wrong home size");
      for (size_t i = 0; i < n; ++i)
        if (!inRange(i, request_.target[i])) throw std::invalid_argument("Invalid home position");
      law_ = std::make_unique<Posture>(request_.target, declare_parameter("speed", 0.30));
      targets_ = create_subscription<JointState>("target", 1, [this](JointState::ConstSharedPtr msg) {
        if (!receive(*msg, true)) RCLCPP_WARN(get_logger(), "Rejected target");
      });
    }
    states_ = create_subscription<JointState>("joint_states", 1,
        [this](JointState::ConstSharedPtr msg) { receive(*msg, false); });
    output_ = create_publisher<JointState>("command", 1);
    worker_ = std::thread(&ControllerFrame::run, this);
  }

  ~ControllerFrame() override {
    running_ = false;
    if (worker_.joinable()) worker_.join();
  }

 private:
  bool inRange(size_t i, double x) const {
    return std::isfinite(x) && x >= lower_[i] && x <= upper_[i];
  }

  bool receive(const JointState& msg, bool target) {
    // Sparse targets are allowed. Measurements must cover every port.
    if (msg.name.empty() || msg.name.size() != msg.position.size() ||
        (!target && msg.name.size() != names_.size()) ||
        (target && (!msg.velocity.empty() || !msg.effort.empty()))) return false;
    std::lock_guard<std::mutex> lock(mutex_);
    Values next = target ? request_.target : Values(names_.size());
    std::vector<bool> seen(names_.size());
    for (size_t k = 0; k < msg.name.size(); ++k) {
      auto it = std::find(names_.begin(), names_.end(), msg.name[k]);
      size_t i = it - names_.begin();
      double x = msg.position[k];
      if (it == names_.end() || seen[i] || !std::isfinite(x) || (target && !inRange(i, x)))
        return false;
      next[i] = x;
      seen[i] = true;
    }
    if (target) request_.target = std::move(next);
    else { positions_ = std::move(next); state_time_ = Clock::now(); }
    return true;
  }

  void advance(double dt) {
    Values position;
    Request request;
    {
      std::lock_guard<std::mutex> lock(mutex_);
      const auto time = Clock::now();
      if (positions_.empty() || time - state_time_ >= 100ms) return;
      position = positions_;
      request = request_;
      if (wheels_ && time - twist_time_ >= 300ms) request = Request{};
    }
    JointState command;
    command.header.stamp = now();
    command.name = names_;
    auto& values = wheels_ ? command.velocity : command.position;
    values = law_->advance(dt, position, request);
    output_->publish(command);
  }

  void run() {
    auto previous = Clock::now();
    auto next = previous;
    while (running_ && rclcpp::ok()) {
      auto time = Clock::now();
      double dt = std::chrono::duration<double>(time - previous).count();
      previous = time;
      advance(std::clamp(dt, 0., 0.02));
      next += 5ms;
      if (next < Clock::now()) next = Clock::now() + 5ms;
      std::this_thread::sleep_until(next);
    }
  }
};

int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  try {
    rclcpp::spin(std::make_shared<ControllerFrame>());
  } catch (const std::exception& e) {
    RCLCPP_ERROR(rclcpp::get_logger("controller"), "%s", e.what());
    if (rclcpp::ok()) rclcpp::shutdown();
    return 1;
  }
  if (rclcpp::ok()) rclcpp::shutdown();
}
