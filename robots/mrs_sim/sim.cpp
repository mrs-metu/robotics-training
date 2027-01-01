#include "viewer.hpp"

#include <geometry_msgs/msg/pose_stamped.hpp>
#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/joint_state.hpp>
#include <std_msgs/msg/bool.hpp>
#include <tf2_msgs/msg/tf_message.hpp>
#include <atomic>
#include <chrono>
#include <mutex>
#include <thread>

using JointState = sensor_msgs::msg::JointState;
using Pose = geometry_msgs::msg::PoseStamped;
using Fresh = std_msgs::msg::Bool;
using TF = tf2_msgs::msg::TFMessage;
using Clock = std::chrono::steady_clock;
using namespace std::chrono_literals;

class Simulator : public rclcpp::Node {
  Names names_;
  bool wheels_, display_;
  std::string frame_;
  std::unique_ptr<Plant> plant_;
  rclcpp::Subscription<JointState>::SharedPtr input_;
  rclcpp::Publisher<JointState>::SharedPtr states_;
  rclcpp::Publisher<Pose>::SharedPtr poses_;
  rclcpp::Publisher<TF>::SharedPtr transforms_;
  rclcpp::Publisher<Fresh>::SharedPtr status_;
  std::mutex mutex_;
  Values setpoint_, render_qpos_;
  Clock::time_point received_{};
  std::atomic<bool> running_{false};
  std::thread physics_;

 public:
  Simulator() : Node("simulator") {
    names_ = declare_parameter<Names>("joints", Names{});
    auto mode = declare_parameter("mode", std::string("position"));
    wheels_ = mode == "velocity";
    if (!wheels_ && mode != "position") throw std::runtime_error("Invalid mode");
    display_ = declare_parameter("viewer", false);
    frame_ = declare_parameter("frame", std::string("base_link"));
    plant_ = std::make_unique<Plant>(
      declare_parameter("scene", std::string{}), names_,
      declare_parameter<Names>("actuator_names", Names{}),
      declare_parameter("keyframe", std::string{}),
      declare_parameter("body", std::string{}));
    states_ = create_publisher<JointState>("joint_states", 1);
    poses_ = create_publisher<Pose>("base_pose", 1);
    transforms_ = create_publisher<TF>("/tf", 10);
    status_ = create_publisher<Fresh>("command_fresh", 1);
    input_ = create_subscription<JointState>("command", 1, [this](JointState::ConstSharedPtr msg) {
      if (!accept(*msg)) RCLCPP_WARN_THROTTLE(get_logger(), *get_clock(), 2000,
        "Rejected command. Check names, mode, units and actuator limits.");
    });
  }

  std::unique_ptr<Viewer> viewer() const {
    return display_ ? std::make_unique<Viewer>(plant_->model()) : nullptr;
  }

  Values imageState() {
    std::lock_guard<std::mutex> lock(mutex_);
    return render_qpos_;
  }

  void start() {
    running_ = true;
    physics_ = std::thread(&Simulator::run, this);
  }

  ~Simulator() override {
    running_ = false;
    if (physics_.joinable()) physics_.join();
  }

 private:
  // Validate the entire packet before replacing the previous one. Wire order is arbitrary.
  bool accept(const JointState& msg) {
    const auto& values = wheels_ ? msg.velocity : msg.position;
    if (msg.name.size() != names_.size() || values.size() != names_.size() ||
        !msg.effort.empty() || !(wheels_ ? msg.position : msg.velocity).empty()) return false;
    Values sorted(names_.size());
    for (size_t i = 0; i < names_.size(); ++i) {
      auto it = std::find(msg.name.begin(), msg.name.end(), names_[i]);
      if (it == msg.name.end()) return false;
      sorted[i] = values[it - msg.name.begin()];
      if (!plant_->valid(i, sorted[i])) return false;
    }
    std::lock_guard<std::mutex> lock(mutex_);
    setpoint_ = std::move(sorted);
    received_ = Clock::now();
    return true;
  }

  // Only this thread accesses live mjData. A position servo holds its last reference
  // on timeout. A velocity servo receives zero instead. Timeouts use a monotonic clock.
  void run() {
    auto period = std::chrono::duration_cast<Clock::duration>(
      std::chrono::duration<double>(plant_->model()->opt.timestep));
    auto next = Clock::now();
    auto report = next;
    Values command;
    Plant::Sample sample;
    while (running_ && rclcpp::ok()) {
      bool fresh;
      {
        std::lock_guard<std::mutex> lock(mutex_);
        fresh = !setpoint_.empty() && Clock::now() - received_ < 250ms;
        if (fresh) command = setpoint_;
        else if (wheels_) command.assign(names_.size(), 0.);
        else command.clear();  // mjData.ctrl persists between steps.
      }
      plant_->step(command);
      if (next >= report) {
        plant_->read(sample, display_);
        if (display_) {
          std::lock_guard<std::mutex> lock(mutex_);
          render_qpos_ = sample.render_qpos;
        }
        publish(sample, fresh);
        report = next + 10ms;
      }
      next += period;
      if (Clock::now() > next + 5*period) next = Clock::now();
      std::this_thread::sleep_until(next);
    }
  }

  void publish(const Plant::Sample& s, bool active) {
    JointState state;
    state.header.stamp = now();
    state.name = names_;
    state.position = s.q;
    state.velocity = s.dq;
    state.effort = s.effort;
    states_->publish(state);

    Pose pose;
    pose.header.stamp = state.header.stamp;
    pose.header.frame_id = "world";
    auto& p = pose.pose.position;
    auto& q = pose.pose.orientation;
    p.x = s.xyz[0]; p.y = s.xyz[1]; p.z = s.xyz[2];
    q.w = s.wxyz[0]; q.x = s.wxyz[1]; q.y = s.wxyz[2]; q.z = s.wxyz[3];
    poses_->publish(pose);

    TF tf;
    auto& t = tf.transforms.emplace_back();
    t.header = pose.header;
    t.child_frame_id = frame_;
    t.transform.translation.x = p.x;
    t.transform.translation.y = p.y;
    t.transform.translation.z = p.z;
    t.transform.rotation = q;
    transforms_->publish(tf);
    Fresh fresh;
    fresh.data = active;
    status_->publish(fresh);
  }
};

int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  try {
    auto robot = std::make_shared<Simulator>();
    auto view = robot->viewer();
    robot->start();
    if (!view) rclcpp::spin(robot);
    else {
      std::thread ros([&] { rclcpp::spin(robot); });
      while (rclcpp::ok()) {
        auto q = robot->imageState();
        if (!q.empty() && !view->draw(q)) break;
        std::this_thread::sleep_for(30ms);
      }
      if (rclcpp::ok()) rclcpp::shutdown();
      ros.join();
    }
  } catch (const std::exception& e) {
    RCLCPP_ERROR(rclcpp::get_logger("simulator"), "%s", e.what());
    if (rclcpp::ok()) rclcpp::shutdown();
    return 1;
  }
  if (rclcpp::ok()) rclcpp::shutdown();
}
