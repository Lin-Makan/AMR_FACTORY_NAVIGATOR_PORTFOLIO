# 02 — Project Objectives and Scope

> **Diagram status:** Project workflow and scope map. It describes the development and evidence workflow, not a claim that every stage has identical completion or validation status.

```mermaid
flowchart TD
    A["AMR_FACTORY_NAVIGATOR"] --> B["Build simulated factory and AMR model"]
    B --> C["Configure ROS 2 and drive control"]
    C --> D["Test linear and angular motion"]
    D --> E["Record robot telemetry to MCAP"]
    E --> F["Extract data with Python"]
    F --> G["Calculate motion and geometry metrics"]
    G --> H["Generate graphs and engineering report"]
    C --> I["Explore localization and Nav2"]
    I --> J["Review map, AMCL pose, TF and navigation topics"]
    H --> K["Portfolio evidence"]
    J --> K

    K --> L["Document limitations and future work"]

    subgraph IN["Included in this portfolio"]
        M["ROS 2 + Gazebo simulation"]
        N["Differential-drive motion analysis"]
        O["LiDAR, odometry and TF data"]
        P["MCAP / Python / visual evidence"]
    end

    subgraph OUT["Outside current validation scope"]
        Q["Physical robot testing"]
        R["Real-world traction / slip validation"]
        S["Production deployment certification"]
    end
```

## Main objectives
1. Explore AMR movement in a simulated factory.
2. Study differential-drive linear and angular motion.
3. Examine LiDAR, odometry and coordinate-transform data.
4. Explore map-based localization with AMCL and navigation with Nav2.
5. Record and analyse ROS 2 telemetry.
6. Compare theoretical calculations with simulated measurements.
7. Explain results, verification methods and limitations.

## Scope boundary
This is a simulation-based learning and portfolio project. It does not claim physical robot testing, real-world safety certification or production readiness.
