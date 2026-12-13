import csv
import json
import math
from pathlib import Path

ROOT = Path.home() / "ros2_ws/amr_physics_analysis"
DATA = ROOT / "extracted_data"
OUT = ROOT / "calculation_results"

# Both configurations are retained for comparison.
RADII = {"controller": 0.10, "URDF": 0.12}
SEPARATIONS = {"controller": 0.54, "URDF": 0.64}

def read_csv(folder, filename):
    path = folder / filename
    if not path.exists():
        return []
    with path.open() as f:
        return list(csv.DictReader(f))

def unwrap_angles(values):
    result = []
    offset = 0
    previous = None
    for angle in values:
        if previous is not None:
            change = angle - previous
            if change > math.pi:
                offset -= 2 * math.pi
            elif change < -math.pi:
                offset += 2 * math.pi
        result.append(angle + offset)
        previous = angle
    return result

results = []

for folder in sorted(DATA.iterdir()):
    if not folder.is_dir():
        continue

    name = folder.name
    joints = read_csv(folder, "joint_states.csv")
    odom = read_csv(folder, "odometry.csv")

    print("\n" + "=" * 60)
    print("RECORDING:", name)

    result = {"recording": name}

    # Odometry displacement and travelled path
    if len(odom) >= 2:
        xs = [float(r["x"]) for r in odom]
        ys = [float(r["y"]) for r in odom]
        yaws = unwrap_angles([float(r["yaw_rad"]) for r in odom])

        dx = xs[-1] - xs[0]
        dy = ys[-1] - ys[0]
        displacement = math.hypot(dx, dy)
        path_length = sum(
            math.hypot(xs[i] - xs[i-1], ys[i] - ys[i-1])
            for i in range(1, len(xs))
        )
        yaw_change = yaws[-1] - yaws[0]

        result.update({
            "odom_dx_m": dx,
            "odom_dy_m": dy,
            "odom_displacement_m": displacement,
            "odom_path_length_m": path_length,
            "odom_yaw_change_rad": yaw_change,
            "odom_yaw_change_deg": math.degrees(yaw_change)
        })

        print(f"Odometry X change:       {dx:.6f} m")
        print(f"Odometry Y change:       {dy:.6f} m")
        print(f"Net displacement:        {displacement:.6f} m")
        print(f"Accumulated path length: {path_length:.6f} m")
        print(f"Unwrapped yaw change:    {yaw_change:.6f} rad")
        print(f"Yaw change:              {math.degrees(yaw_change):.3f} degrees")

    # Wheel rotation and theoretical travel
    if len(joints) >= 2:
        first = json.loads(joints[0]["positions_rad"])
        last = json.loads(joints[-1]["positions_rad"])

        names = json.loads(joints[0]["names"])
        deltas = [b - a for a, b in zip(first, last)]

        print("\nWheel measurements:")

        for joint, delta in zip(names, deltas):
            revolutions = delta / (2 * math.pi)
            print(f"{joint}:")
            print(f"  Rotation: {delta:.6f} rad")
            print(f"  Revolutions: {revolutions:.6f}")

            result[joint + "_delta_rad"] = delta
            result[joint + "_revolutions"] = revolutions

            for label, radius in RADII.items():
                distance = delta * radius
                result[f"{joint}_{label}_travel_m"] = distance
                print(f"  {label} radius travel: {distance:.6f} m")

        if len(deltas) >= 2:
            left_delta, right_delta = deltas[0], deltas[1]

            print("\nDifferential-drive theoretical rotation:")
            for label, radius in RADII.items():
                for sep_label, separation in SEPARATIONS.items():
                    angle = radius * (right_delta-left_delta) / separation
                    print(
                        f"  Radius {label}, separation {sep_label}: "
                        f"{angle:.6f} rad ({math.degrees(angle):.2f} deg)"
                    )
                    result[f"theoretical_yaw_{label}_{sep_label}_rad"] = angle

    else:
        print("\nWheel calculations unavailable: no joint-state samples.")

    results.append(result)

# Save combined results
output = OUT / "all_recordings_physics_summary.csv"
columns = sorted({key for row in results for key in row})

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(results)

print("\n" + "=" * 60)
print("CALCULATIONS FINISHED")
print("Saved:", output)
