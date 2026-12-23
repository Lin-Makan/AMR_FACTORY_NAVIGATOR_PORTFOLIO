cmake_minimum_required(VERSION 3.8)
project(amr_cpp_drive_demo)

if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
endif()

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(std_msgs REQUIRED)

add_executable(differential_drive_node
  src/differential_drive_node.cpp
)

ament_target_dependencies(differential_drive_node
  rclcpp
  geometry_msgs
  std_msgs
)

install(TARGETS
  differential_drive_node
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
