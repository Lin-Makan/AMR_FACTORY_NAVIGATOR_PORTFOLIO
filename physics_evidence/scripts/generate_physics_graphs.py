import csv
import math
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path.home() / "ros2_ws/amr_physics_analysis"
CSV_FILE = ROOT / "calculation_results/all_recordings_physics_summary.csv"
OUT = ROOT / "graphs"
OUT.mkdir(parents=True, exist_ok=True)

with CSV_FILE.open() as f:
    rows = list(csv.DictReader(f))

data = {r["recording"]: r for r in rows}

# GRAPH 1: Linear movement
r = data["reverse_obstacle"]

labels = [
    "Odometry displacement",
    "Left wheel (controller)",
    "Right wheel (controller)",
    "Left wheel (URDF)",
    "Right wheel (URDF)"
]

values = [
    float(r["odom_displacement_m"]),
    float(r["left_wheel_joint_controller_travel_m"]),
    float(r["right_wheel_joint_controller_travel_m"]),
    float(r["left_wheel_joint_URDF_travel_m"]),
    float(r["right_wheel_joint_URDF_travel_m"])
]

plt.figure(figsize=(10, 6))
bars = plt.bar(labels, values)
plt.title("AMR Linear Movement: Wheel Travel vs Odometry")
plt.ylabel("Distance (metres)")
plt.xticks(rotation=20, ha="right")
plt.grid(axis="y", alpha=0.3)

for bar, value in zip(bars, values):
    plt.text(bar.get_x() + bar.get_width()/2, value,
             f"{value:.3f} m", ha="center", va="bottom")

plt.tight_layout()
plt.savefig(OUT / "01_linear_movement_comparison.png", dpi=160)
plt.close()

# GRAPH 2: Angular movement
r = data["rotation"]

labels = [
    "Measured odometry",
    "Controller radius + separation",
    "Controller radius + URDF separation",
    "URDF radius + controller separation",
    "URDF radius + separation"
]

values = [
    float(r["odom_yaw_change_deg"]),
    math.degrees(float(r["theoretical_yaw_controller_controller_rad"])),
    math.degrees(float(r["theoretical_yaw_controller_URDF_rad"])),
    math.degrees(float(r["theoretical_yaw_URDF_controller_rad"])),
    math.degrees(float(r["theoretical_yaw_URDF_URDF_rad"]))
]

plt.figure(figsize=(10, 6))
bars = plt.bar(labels, values)
plt.title("AMR Angular Movement: Measured vs Theoretical Rotation")
plt.ylabel("Angular rotation (degrees)")
plt.xticks(rotation=20, ha="right")
plt.grid(axis="y", alpha=0.3)

for bar, value in zip(bars, values):
    plt.text(bar.get_x() + bar.get_width()/2, value,
             f"{value:.2f}°", ha="center", va="bottom")

plt.tight_layout()
plt.savefig(OUT / "02_angular_movement_comparison.png", dpi=160)
plt.close()

# GRAPH 3: Geometry configuration comparison
labels = ["Wheel radius", "Wheel separation"]
controller = [0.10, 0.54]
urdf = [0.12, 0.64]

x = range(len(labels))
width = 0.35

plt.figure(figsize=(8, 6))
bars1 = plt.bar([i-width/2 for i in x], controller, width,
                label="Controller")
bars2 = plt.bar([i+width/2 for i in x], urdf, width,
                label="URDF")

plt.title("AMR Geometry: Controller vs URDF")
plt.ylabel("Measurement (metres)")
plt.xticks(list(x), labels)
plt.legend()
plt.grid(axis="y", alpha=0.3)

for bars in [bars1, bars2]:
    for bar in bars:
        value = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, value,
                 f"{value:.2f} m", ha="center", va="bottom")

plt.tight_layout()
plt.savefig(OUT / "03_geometry_configuration_comparison.png", dpi=160)
plt.close()

print("\nTHREE GRAPHS GENERATED SUCCESSFULLY")
for path in sorted(OUT.glob("*.png")):
    print(path)
