# 01 — AMR_FACTORY_NAVIGATOR: Overall System Architecture

> **Diagram status:** High-level project architecture. It represents the implemented simulation and analysis workflow at a system level; it is not a claim that every navigation component was active in every recording.

```mermaid
flowchart TB
    subgraph SIM["Simulation environment"]
        GZ["Gazebo Sim 8"]
        WORLD["Factory world and map"]
        ROBOT["AMR robot model (URDF)"]
        GZ --- WORLD
        GZ --- ROBOT
    end

    subgraph ROS["ROS 2 Jazzy"]
        RSP["robot_state_publisher"]
        CTRL["ros2_control / differential-drive controller"]
        LIDAR["LiDAR /scan"]
        ODOM["Wheel odometry"]
        TF["TF transforms"]
        MAP["map_server / map"]
        AMCL["AMCL localization"]
        NAV["Nav2 navigation"]
    end

    subgraph DATA["Recording and engineering analysis"]
        MCAP["MCAP recordings"]
        PY["Python extraction and analysis"]
        PHYS["Motion and geometry calculations"]
        REPORT["Graphs and engineering report"]
    end

    ROBOT --> CTRL
    ROBOT --> LIDAR
    CTRL --> ODOM
    RSP --> TF
    LIDAR -->|"scan data"| AMCL
    MAP --> AMCL
    ODOM --> AMCL
    TF --> AMCL
    AMCL --> NAV
    NAV -->|"velocity commands"| CTRL
    GZ <-->|"simulation / bridge connections"| ROS
    ROS --> MCAP
    MCAP --> PY --> PHYS --> REPORT
```

## Explanation
- Gazebo Sim provides the simulated factory environment and robot.
- ROS 2 connects the robot description, drive controller, sensor streams, localization and navigation components.
- LiDAR, odometry, map data and TF are important inputs to localization and navigation.
- ROS 2 data can be recorded to MCAP and analysed with Python.
- The project is simulation-only; no physical robot validation is claimed.

## Evidence to place beside this diagram
- Gazebo factory screenshot.
- Robot movement and rotation recordings.
- BAGEL/Foxglove view showing the map, AMCL pose and available Nav2 topics.
- MCAP analysis report and graphs.

## Verification note
A component appearing in this conceptual diagram does not prove it was active or correctly connected during every run. Use topic, node, QoS, timestamp and publisher/subscriber audits to verify each recorded scenario.
