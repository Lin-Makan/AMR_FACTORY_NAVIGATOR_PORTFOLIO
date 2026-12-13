# AMR_FACTORY_NAVIGATOR
## ROS 2 Autonomous Mobile Robot Simulation and Engineering Portfolio

### Project Overview

AMR_FACTORY_NAVIGATOR is a simulation-based Autonomous Mobile Robot (AMR)
engineering project developed using ROS 2 Jazzy and Gazebo Sim.

The project demonstrates differential-drive robot simulation, motion,
localization, navigation, telemetry extraction and mathematical analysis.

This is a simulation-only portfolio project. No physical robot testing
is claimed.

### Technology Stack

- ROS 2 Jazzy
- Gazebo Sim
- Nav2 navigation stack
- AMCL localization
- Python
- C++
- URDF robot description
- ros2_control
- LiDAR and odometry
- MCAP telemetry recordings
- BAGEL visualization
- Mathematics and physics analysis

### Engineering Demonstrations

1. Linear robot movement.
2. Angular movement and in-place rotation.
3. Factory environment and obstacle scenario.
4. ROS 2 telemetry recording and extraction.
5. Odometry and wheel-joint analysis.
6. Differential-drive mathematical calculations.
7. Controller and URDF geometry comparison.
8. Navigation-related telemetry analysis.

### Mathematics and Physics

The project analyses:

- Wheel circumference: C = 2πr
- Wheel angular displacement: Δφ
- Wheel revolutions: N = Δφ / 2π
- Theoretical wheel travel: s = rΔφ
- Robot displacement: d = √(Δx² + Δy²)
- Differential-drive heading change:
  Δθ = r(Δφ_right - Δφ_left) / b

The analysis uses extracted ROS 2 MCAP telemetry.

### Key Results

**Linear movement scenario**
- Odometry displacement: approximately 3.2692 m.
- Controller-radius wheel travel agrees closely with odometry.

**Angular movement scenario**
- Measured yaw change: approximately 636.986°.
- Controller-geometry theoretical yaw: approximately 636.990°.
- Opposing wheel rotations are consistent with in-place rotation.

**Autonomous-navigation recording**
- Map, TF, odometry, planned path and navigation-related telemetry extracted.
- The recording has limited AMCL pose samples and is not presented as
  independent proof of a long autonomous journey.

### Physics Evidence

See `physics_evidence/` for:

- Engineering report.
- Extracted MCAP reports.
- Physics calculation CSV.
- Three generated graphs.
- Python extraction and calculation scripts.

### Engineering Limitations

- Simulation results are not physical robot test results.
- Controller and URDF wheel geometry differ.
- Theoretical wheel travel assumes the selected wheel radius.
- The autonomous MCAP contains no wheel joint-state samples.
- Planned paths must not be confused with actual travelled distance.
- Localization accuracy requires sufficient timestamped pose evidence.

### Project Status

The simulation demonstrations and initial mathematics and physics
analysis are completed. Portfolio presentation and publication are
the remaining delivery activities.

### Author's Project Scope

This project demonstrates practical learning and engineering development
through simulation, ROS 2 telemetry, mathematical analysis and technical
documentation.
