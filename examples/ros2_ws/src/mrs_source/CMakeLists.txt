cmake_minimum_required(VERSION 3.8)
project(mrs_source)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)

add_executable(angle_source src/angle_source.cpp)
target_compile_features(angle_source PRIVATE cxx_std_17)
ament_target_dependencies(angle_source rclcpp std_msgs)
install(TARGETS angle_source DESTINATION lib/${PROJECT_NAME})

ament_package()
