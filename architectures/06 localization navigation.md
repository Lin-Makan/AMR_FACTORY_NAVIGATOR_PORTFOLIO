# 06 — Localization and Navigation

> **Diagram status:** Functional Nav2/AMCL concept. The diagram shows the intended data relationships. It must not be read as proof that every connection or a complete autonomous route was verified in the available dataset.

```mermaid
flowchart TD
    MAP["Occupancy grid map (/map)"]
    LIDAR["LiDAR observations (/scan)"]
    ODOM["Wheel odometry"]
    TF["Coordinate transforms (/tf)"]

    AMCL["AMCL: estimate robot pose"]
    POSE["Estimated pose (/amcl_pose)"]
    GOAL["Navigation goal"]
    NAV2["Nav2 navigation stack"]
    PLAN["Path / plan"]
    VEL["Navigation velocity commands"]
    CTRL["Differential-drive controller"]
    ROBOT["Simulated AMR in Gazebo"]

    MAP --> AMCL
    LIDAR --> AMCL
    ODOM --> AMCL
    TF --> AMCL
    AMCL --> POSE
    POSE --> NAV2
    GOAL --> NAV2
    MAP --> NAV2
    LIDAR --> NAV2
    NAV2 --> PLAN
    NAV2 --> VEL
    VEL --> CTRL --> ROBOT
    ROBOT --> ODOM
    ROBOT --> LIDAR
```

## Component roles
- **Map:** Represents the known environment.
- **LiDAR:** Supplies range observations of nearby surfaces and obstacles.
- **Odometry:** Estimates motion from the drive system.
- **TF:** Relates coordinate frames such as `map`, `odom` and `base_link`.
- **AMCL:** Estimates the robot pose on the map.
- **Nav2:** Provides planning and navigation behaviours for goals.

## Evidence limitation
One autonomous MCAP recording contains only three `/amcl_pose` messages and a small measured displacement. Treat it as limited telemetry evidence, not proof of a long, robust autonomous journey. Pair the diagram with the actual video and per-topic recording counts.
