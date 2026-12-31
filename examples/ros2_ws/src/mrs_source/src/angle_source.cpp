#include <chrono>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

namespace {
constexpr int ticks_per_turn = 4096;
constexpr int step_ticks = 1024;
constexpr double radians_per_turn = 6.283185307179586;

double ticks_to_radians(int ticks) {
  return radians_per_turn * ticks / ticks_per_turn;
}
}  // namespace

class AngleSource : public rclcpp::Node {
 public:
  AngleSource() : Node("angle_source") {
    publisher_ = create_publisher<Message>("angle_rad", rclcpp::QoS(10));
    timer_ = create_wall_timer(std::chrono::milliseconds(100), [this]() {
      Message message;
      message.data = ticks_to_radians(tick_);
      publisher_->publish(message);
      tick_ = (tick_ + step_ticks) % ticks_per_turn;
    });
  }

 private:
  using Message = std_msgs::msg::Float64;
  rclcpp::Publisher<Message>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  int tick_ = 0;
};

int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<AngleSource>());
  rclcpp::shutdown();
  return 0;
}
