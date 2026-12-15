# 08 — Project Challenges and Engineering Limitations

> **Diagram status:** Engineering review and verification workflow. It distinguishes observed evidence from assumptions and future work.

```mermaid
flowchart TD
    A["Run simulation and record MCAP"] --> B["Inspect nodes, topics and message data"]
    B --> C["Check publishers, subscribers, types and QoS"]
    C --> D["Check timestamps, rates and data freshness"]
    D --> E["Extract data with Python"]
    E --> F["Calculate motion and geometry metrics"]
    F --> G["Compare theory with recorded simulation"]
    G --> H{"Is the evidence sufficient?"}
    H -->|"Yes"| I["Document result and supporting evidence"]
    H -->|"No / incomplete"| J["State limitation and identify further test"]
    J --> K["Plan controlled follow-up validation"]
    K --> A
```

## Challenges and limitations identified
- The project has been developed in simulation only; no physical robot testing has been performed.
- Theoretical wheel travel depends on the wheel-radius parameter used. The controller radius (0.10 m) and URDF radius (0.12 m) differed in the analysis.
- Simulated calculations do not prove real-world traction, wheel slip or mechanical accuracy.
- Some recordings contain limited localization or navigation samples.
- A planned path is not the same as the path actually travelled.
- Topic presence alone does not prove a healthy publisher-to-subscriber connection.
- Recorded topic sets and rates vary between datasets.

## Good engineering practice
Report the data source, calculation assumptions, units, sample counts and uncertainty. Separate measured values, theoretical estimates, observed behaviour and future work.

## Future work
- Reconcile robot geometry parameters.
- Repeat controlled motion and localization tests.
- Improve the completeness and consistency of telemetry recordings.
- Verify communication paths and QoS before navigation tests.
- Extend dashboard and visualization work after core evidence is documented.
