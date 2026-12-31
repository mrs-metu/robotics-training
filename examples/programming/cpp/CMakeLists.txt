cmake_minimum_required(VERSION 3.16)
project(encoder_lab LANGUAGES CXX)

add_library(encoder SHARED encoder.cpp)
target_compile_features(encoder PUBLIC cxx_std_17)
target_include_directories(encoder PUBLIC ${CMAKE_CURRENT_SOURCE_DIR})

add_executable(read_encoder main.cpp)
target_link_libraries(read_encoder PRIVATE encoder)

install(TARGETS encoder read_encoder
    LIBRARY DESTINATION lib
    RUNTIME DESTINATION bin)
install(FILES encoder.hpp DESTINATION include)

enable_testing()
add_executable(check_encoder check_encoder.cpp)
target_link_libraries(check_encoder PRIVATE encoder)
add_test(NAME encoder_checks COMMAND check_encoder)

# Lesson 2.4
find_package(Threads REQUIRED)
add_executable(log_angles log_angles.cpp)
target_link_libraries(log_angles PRIVATE encoder Threads::Threads)
