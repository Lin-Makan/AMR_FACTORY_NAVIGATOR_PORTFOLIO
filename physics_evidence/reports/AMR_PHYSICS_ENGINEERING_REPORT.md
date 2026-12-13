# AMR_FACTORY_NAVIGATOR
## Mathematics and Physics Engineering Report

### 1. Project overview

This report documents mathematical and physics-based analysis of a simulated
Autonomous Mobile Robot (AMR), using ROS 2 telemetry extracted from MCAP
recordings.

The analysis covers:
- Wheel joint rotation
- Odometry displacement and path length
- Angular orientation change
- Differential-drive theoretical motion
- Controller geometry compared with URDF geometry

All measurements are simulation-derived, not physical robot measurements.

### 2. Mathematical principles

#### 2.1 Wheel circumference

Formula:

C = 2πr

Where:
- C = wheel circumference (metres)
- π ≈ 3.14159
- r = wheel radius (metres)

Controller radius:

C = 2 × π × 0.10 = 0.628319 m

URDF radius:

C = 2 × π × 0.12 = 0.753982 m

#### 2.2 Wheel angular displacement

Formula:


Where:
- Δφ = angular displacement (radians)
- φ_final = final wheel angle
- φ_initial = initial wheel angle

Wheel revolutions:

N = Δφ / (2π)

#### 2.3 Theoretical wheel travel

Formula:

s = r × Δφ

Where:
- s = theoretical wheel travel (metres)
- r = wheel radius (metres)
- Δφ = wheel angular displacement (radians)

#### 2.4 Odometry displacement

Coordinate changes:


Net displacement:

d = √(Δx² + Δy²)

Accumulated path length is calculated by summing the distance between
successive odometry positions:

L = Σ √((x_i - x_(i-1))² + (y_i - y_(i-1))²)

#### 2.5 Differential-drive angular movement

Formula:


Where:
- Δθ = theoretical robot heading change (radians)
- r = wheel radius (metres)
- Δφ_right = right wheel angular displacement
- Δφ_left = left wheel angular displacement
- b = distance between wheel centres (metres)

Radians can be converted to degrees:

Degrees = Radians × 180 / π

### 3. Robot geometry configurations

| Parameter | Controller | URDF |
|---|---:|---:|
| Wheel radius | 0.10 m | 0.12 m |
| Wheel separation | 0.54 m | 0.64 m |

These configurations are kept separate because the installed controller
configuration and robot description contain different geometry values.

### 4. Linear movement and obstacle scenario

Source recording: reverse_obstacle

| Measurement | Result |
|---|---:|
| Left wheel angular displacement | 32.692229 rad |
| Right wheel angular displacement | 32.692211 rad |
| Left wheel revolutions | 5.203130 |
| Right wheel revolutions | 5.203127 |
| Odometry X change | 3.254750 m |
| Odometry Y change | 0.307271 m |
| Net odometry displacement | 3.269222 m |
| Left wheel travel, controller radius | 3.269223 m |
| Right wheel travel, controller radius | 3.269221 m |
| Left wheel travel, URDF radius | 3.923068 m |
| Right wheel travel, URDF radius | 3.923065 m |

The controller-radius wheel travel agrees very closely with odometry
displacement. This is a numerical consistency check between wheel-joint
and odometry measurements.

The source filename is retained for traceability. The velocity commands
show positive linear velocity, so this recording is described as a
linear movement and obstacle scenario rather than confirmed reverse travel.

### 5. Angular movement results

Source recording: rotation

| Measurement | Result |
|---|---:|
| Left wheel angular displacement | -30.017250 rad |
| Right wheel angular displacement | +30.017250 rad |
| Left wheel revolutions | -4.777394 |
| Right wheel revolutions | +4.777394 |
| Odometry displacement | Approximately 0 m |
| Measured odometry yaw change | 636.986° |
| Controller theoretical yaw | 636.990° |

The opposing wheel rotations and near-zero translational displacement
are consistent with an in-place rotation.

The controller geometry produces a theoretical yaw change very close
to the measured odometry yaw change.

### 6. Geometry sensitivity comparison

The rotation calculation produces the following theoretical values:

| Wheel radius | Wheel separation | Theoretical yaw |
|---|---|---:|
| 0.10 m | 0.54 m | 636.99° |
| 0.10 m | 0.64 m | 537.46° |
| 0.12 m | 0.54 m | 764.38° |
| 0.12 m | 0.64 m | 644.95° |

This demonstrates that wheel radius and wheel separation directly affect
the predicted angular movement of a differential-drive robot.

### 7. Autonomous-navigation recording

Source recording: autonomous

| Measurement | Result |
|---|---:|
| Odometry X change | 0.041620 m |
| Odometry Y change | -0.004034 m |
| Net displacement | 0.041816 m |
| Accumulated path length | 0.073646 m |
| Heading change | -7.162° |
| Wheel joint measurements | Not available |

This recording contains navigation-related telemetry, including map,
TF, planned paths, velocity commands and AMCL pose messages.

However, the odometry shows only a small displacement, and the recording
contains only three AMCL pose samples. It should not independently be
presented as proof of a long autonomous journey or continuous localization
accuracy.

The navigation videos and other available map, AMCL and Nav2 evidence
should be assessed separately.

### 8. Engineering limitations

1. All results are simulation-derived.
2. Wheel travel is theoretical and depends on the selected wheel radius.
3. Numerical agreement does not prove the absence of wheel slip.
4. Controller and URDF geometry values differ.
5. The autonomous recording contains no wheel joint-state samples.
6. Command and odometry timestamps require time-base verification before
   calculating instantaneous velocity or acceleration.
7. A planned Nav2 path is not the same as the distance actually travelled.
8. The autonomous MCAP contains limited AMCL pose samples.

### 9. Graphs and supporting evidence

The following graphs accompany this report:

- 01_linear_movement_comparison.png
- 02_angular_movement_comparison.png
- 03_geometry_configuration_comparison.png

The source extraction script, physics calculation script, extracted CSV
data, calculation results and MCAP extraction reports are retained in
the project analysis directory.

### 10. Conclusion

This analysis demonstrates the application of classical mechanics,
kinematics, geometry and mathematical verification to a simulated
differential-drive AMR.

The strongest numerical results are the close agreement between
controller-radius wheel travel and odometry displacement, and between
theoretical and measured angular rotation.

The work also identifies a geometry discrepancy between the controller
and URDF, demonstrating the importance of validating robot geometry
and control parameters.

This report forms part of the engineering evidence for
AMR_FACTORY_NAVIGATOR.
