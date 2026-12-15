# 04 — Robot Model and Differential-Drive Architecture

> **Diagram status:** Kinematic principle schematic. It is not to scale. The dimensions shown in calculations must be identified as controller or URDF parameters, not silently treated as the same value.

```mermaid
flowchart TB
    subgraph ROBOT["Differential-drive AMR — top view"]
        L["Left drive wheel"] --- BODY["Robot chassis / base_link"] --- R["Right drive wheel"]
        LIDAR["LiDAR sensor"] --- BODY
        FRONT["Forward direction (+x)"] --> BODY
    end

    subgraph INPUTS["Motion inputs"]
        VL["Left wheel angular velocity"]
        VR["Right wheel angular velocity"]
    end

    subgraph OUTPUTS["Robot motion"]
        STRAIGHT["Equal wheel speeds: straight motion"]
        TURN["Different wheel speeds: curved motion"]
        SPIN["Opposite wheel speeds: in-place rotation"]
    end

    VL --> ROBOT
    VR --> ROBOT
    ROBOT --> STRAIGHT
    ROBOT --> TURN
    ROBOT --> SPIN
```

## Differential-drive principles
For wheel radius \(r\), wheel separation \(b\), and left/right wheel angular velocities \(\omega_L\) and \(\omega_R\):

- Left wheel linear speed: \(v_L = r\omega_L\)
- Right wheel linear speed: \(v_R = r\omega_R\)
- Robot linear speed: \(v = (v_R + v_L)/2\)
- Robot angular speed: \(\Omega = (v_R - v_L)/b\)

For one full wheel revolution, theoretical wheel travel is the circumference:

\[
C = 2\pi r
\]

## Project-specific parameter caution
The analysis compared a controller wheel radius of 0.10 m with a URDF radius of 0.12 m. These values produce different theoretical wheel-travel estimates. Keep the source of each parameter visible in any table or calculation.

## Evidence
Use the recorded linear-motion and angular-rotation videos, extracted wheel/joint data and odometry analysis. Simulation results do not establish real-world traction or absence of wheel slip.
