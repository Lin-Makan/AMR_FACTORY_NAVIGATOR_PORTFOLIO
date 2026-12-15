# 07 — Obstacles and Autonomous Movement

> **Diagram status:** Obstacle-awareness workflow. This is a conceptual explanation of the navigation process, not a claim that every obstacle scenario was successfully completed or that safety-rated collision avoidance was validated.

```mermaid
flowchart TD
    START["AMR moving in Gazebo"]
    SENSOR["LiDAR publishes range data"]
    COSTMAP["Navigation costmap represents obstacles"]
    PLAN["Planner computes a route"]
    CHECK{"Is the route / next motion acceptable?"}
    COMMAND["Nav2 controller produces velocity command"]
    DRIVE["Drive controller moves simulated robot"]
    UPDATE["New LiDAR and odometry data"]
    REPLAN["Update costmap / replan or adjust motion"]

    START --> SENSOR --> COSTMAP --> PLAN --> CHECK
    CHECK -->|"Yes"| COMMAND --> DRIVE --> UPDATE --> SENSOR
    CHECK -->|"No / obstacle affects route"| REPLAN --> PLAN
```

## What the workflow illustrates
1. The simulated LiDAR observes nearby surfaces.
2. Sensor information can be used by navigation costmaps.
3. Nav2 planning and control components determine a route and movement commands.
4. The simulated drive system responds to velocity commands.
5. New sensor and odometry information supports ongoing updates.

## Evidence to include
- Actual Gazebo or BAGEL recording showing the robot and sensor/map view.
- `/scan` and odometry data from the same recording.
- Navigation topics or costmap views, if captured.
- A clear note describing what the video actually demonstrates.

Do not label a run as successful obstacle avoidance unless the recording shows the obstacle interaction and the robot's response.
