# 03 — Factory Environment Design

> **Diagram status:** Conceptual top-down layout. It illustrates the kinds of factory features represented in the simulation; it is not a measured or exact reproduction of the Gazebo world or occupancy grid.

```mermaid
flowchart TB
    subgraph FACTORY["Conceptual factory floor — top view"]
        ENTRY["Start / staging area"]
        AISLE1["Main travel aisle"]
        STORE1["Storage area"]
        OB1["Obstacle / pallet"]
        AISLE2["Cross aisle"]
        STORE2["Storage area"]
        OB2["Obstacle / crate"]
        GOAL["Example navigation goal"]

        ENTRY --> AISLE1
        AISLE1 --> AISLE2
        STORE1 --- AISLE1
        AISLE1 --- OB1
        AISLE2 --- STORE2
        AISLE2 --- OB2
        AISLE2 --> GOAL
    end

    subgraph SIM["Simulation representation"]
        FLOOR["Gazebo floor and walls"]
        OBJECTS["Static environment objects"]
        MAP["Occupancy grid map"]
        SCAN["Robot LiDAR scan"]
    end

    FLOOR --> MAP
    OBJECTS --> MAP
    SCAN -->|"sensor observations"| LOCAL["Localization / navigation inputs"]
    MAP --> LOCAL
```

## Environment elements
- Factory floor and boundary walls.
- Aisles and open travel areas.
- Storage areas and industrial objects.
- Obstacles used to observe sensor and navigation behaviour.
- A map representation used by localization and navigation workflows.

## How to make this diagram exact
Replace the conceptual layout with a top-down screenshot of the actual Gazebo world or map. Label only objects that are visible in the real simulation. Do not use this schematic as a scale drawing.
