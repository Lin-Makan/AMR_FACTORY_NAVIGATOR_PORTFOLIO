# AMR C++ Differential Drive Demo

## Project Overview

A ROS 2 C++17 differential-drive velocity calculator developed as part of the AMR Factory Navigator simulation portfolio.

The node receives velocity commands, calculates the required left and right wheel angular velocities, and publishes the results through a ROS 2 topic.

## Technology

- Ubuntu 24.04
- ROS 2 Jazzy
- C++17
- CMake
- rclcpp
- geometry_msgs
- std_msgs

## Differential Drive Mathematics

The calculator uses:

Left wheel:

wL = (v - (omega * L / 2)) / r

Right wheel:

wR = (v + (omega * L / 2)) / r

Where:

- v = linear velocity (m/s)
- omega = angular velocity (rad/s)
- L = wheel separation (m)
- r = wheel radius (m)

## AMR Geometry Configuration

- Wheel radius: 0.10 m
- Wheel separation: 0.54 m

These values match the differential-drive controller configuration used in the AMR simulation project.

## ROS 2 Communication

Input:
- Topic: /amr_cpp_drive_demo/cmd_vel
- Message: geometry_msgs/msg/Twist

Output:
- Topic: /amr_cpp_drive_demo/wheel_angular_velocities
- Message: std_msgs/msg/Float64MultiArray

Output array order:
1. Left wheel angular velocity
2. Right wheel angular velocity

## Verified Test Results

### Straight-line movement

Input:
- Linear velocity: 0.5 m/s
- Angular velocity: 0.0 rad/s

Expected and verified output:
- Left wheel: 5.000 rad/s
- Right wheel: 5.000 rad/s

### Left-turn calculation

Input:
- Linear velocity: 0.5 m/s
- Angular velocity: 0.5 rad/s

Expected and verified output:
- Left wheel: 3.650 rad/s
- Right wheel: 6.350 rad/s

The published ROS 2 output was independently verified using ros2 topic echo.

## Build Instructions

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select amr_cpp_drive_demo
source ~/ros2_ws/install/setup.bash


```

## Run the Node

```bash
ros2 run amr_cpp_drive_demo differential_drive_node
```

## Test the Node

```bash
ros2 topic pub --once /amr_cpp_drive_demo/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.5}, angular: {z: 0.5}}"
ros2 topic echo --once /amr_cpp_drive_demo/wheel_angular_velocities
```

## Engineering Scope and Limitations

This package demonstrates C++ implementation of differential-drive mathematics and ROS 2 publisher/subscriber communication.

It is an isolated calculation demo. It does not directly control Gazebo wheel joints, physical motor drivers, or a deployed AMR. Physical hardware integration remains future work.

## License

Apache-2.0
