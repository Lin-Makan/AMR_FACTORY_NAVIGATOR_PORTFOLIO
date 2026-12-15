# 05 — ROS 2 Software Architecture

> **Diagram status:** Logical ROS 2 communication architecture. Topic names are based on project records; confirm exact message types, QoS, active publishers/subscribers and timestamps for each run before describing a connection as verified.

```mermaid
flowchart LR
    subgraph SIM["Gazebo / ros_gz"]
        GZ["Gazebo Sim"]
        BRIDGE["ROS–Gazebo bridge"]
    end

    subgraph CONTROL["Robot state and control"]
        RSP["robot_state_publisher"]
        JS["/joint_states"]
        DDC["diff_drive_controller"]
        ODOM["/diff_drive_controller/odom"]
        CMD["controller command input"]
    end

    subgraph SENSORS["Sensors and transforms"]
        SCAN["/scan"]
        TF["/tf and /tf_static"]
    end

    subgraph NAV["Localization and navigation (when active)"]
        MAP["/map"]
        AMCL["amcl"]
        NAV2["Nav2"]
        NAVCMD["/cmd_vel_nav or /cmd_vel_smoothed"]
    end

    GZ <--> BRIDGE
    BRIDGE --> SCAN
    BRIDGE --> DDC
    DDC --> JS
    DDC --> ODOM
    RSP --> TF
    SCAN --> AMCL
    ODOM --> AMCL
    TF --> AMCL
    MAP --> AMCL
    AMCL --> NAV2
    NAV2 --> NAVCMD --> CMD --> DDC
```

## Important topics seen in project recordings
- `/scan`
- `/joint_states`
- `/diff_drive_controller/odom` (some extracted datasets use `/odom`)
- `/tf` and `/tf_static`
- `/map`
- `/amcl_pose`
- `/plan`
- `/cmd_vel_nav`
- `/cmd_vel_smoothed`
- `/diff_drive_controller/cmd_vel`

## Engineering verification
For every claimed data path, audit:
1. Publisher and subscriber nodes.
2. Message type.
3. QoS compatibility.
4. Timestamp freshness and rate.
5. Full publisher-to-subscriber chain.

A topic name or node existing by itself is not proof of a working communication path. Topic availability also varied between recordings.
