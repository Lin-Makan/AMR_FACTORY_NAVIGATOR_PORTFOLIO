import csv
import json
import math
from pathlib import Path
from contextlib import ExitStack

import rosbag2_py
import numpy as np

from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message


ROOT = Path.home() / "ros2_ws" / "amr_physics_analysis"

BAGS = {
    "rotation": Path.home() / "amr_mcap_download/AMR_TWO_MIN_ROTATION_20261030_161316/AMR_TWO_MIN_ROTATION_20261030_161316_0.mcap",

    "reverse_obstacle": Path.home() / "amr_mcap_download/AMR_REVERSE_OBSTACLE_ROTATION_20261030_162531/AMR_REVERSE_OBSTACLE_ROTATION_20261030_162531_0.mcap",

    "autonomous": Path.home() / "ros2_ws/recordings/AMR_NAV2_AUTONOMOUS_20261012_162509/AMR_NAV2_AUTONOMOUS_20261012_162509_0.mcap",
}


def stamp_ns(stamp):
    return stamp.sec * 1_000_000_000 + stamp.nanosec


def get_yaw(q):
    return math.atan2(
        2.0 * (q.w * q.z + q.x * q.y),
        1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    )


def json_array(values):
    return json.dumps(list(values))


def make_csv(stack, folder, name, fields):
    path = folder / f"{name}.csv"
    handle = stack.enter_context(path.open("w", newline=""))
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    return writer


def extract_bag(label, bag_path):

    print(f"\n===== PROCESSING: {label} =====")

    if not bag_path.is_file():
        print(f"ERROR: MCAP NOT FOUND: {bag_path}")
        return {"error": "File not found"}

    output = ROOT / "extracted_data" / label
    output.mkdir(parents=True, exist_ok=True)

    reader = rosbag2_py.SequentialReader()

    reader.open(
        rosbag2_py.StorageOptions(
            uri=str(bag_path),
            storage_id="mcap"
        ),
        rosbag2_py.ConverterOptions("", "")
    )

    topic_types = {
        item.name: item.type
        for item in reader.get_all_topics_and_types()
    }

    counts = {}
    errors = {}
    selected = {
        "/diff_drive_controller/odom": "odometry",
        "/diff_drive_controller/cmd_vel": "velocity_commands",
        "/joint_states": "joint_states",
        "/scan": "lidar",
        "/tf": "tf",
        "/amcl_pose": "amcl_pose",
        "/map": "map",
        "/plan": "nav2_plan",
    }

    summary = {
        "recording": label,
        "file": str(bag_path),
        "file_size_bytes": bag_path.stat().st_size,
        "topics": topic_types,
        "message_counts": counts,
        "decode_errors": errors,
    }

    with ExitStack() as stack:

        writers = {}

        fields = {
            "odometry": [
                "bag_time_ns", "header_time_ns",
                "frame_id", "child_frame_id",
                "x", "y", "z", "yaw_rad",
                "linear_x", "linear_y", "linear_z",
                "angular_x", "angular_y", "angular_z",
                "covariance_x", "covariance_y",
                "covariance_yaw"
            ],

            "velocity_commands": [
                "bag_time_ns", "header_time_ns", "frame_id",
                "linear_x", "linear_y", "linear_z",
                "angular_x", "angular_y", "angular_z"
            ],

            "joint_states": [
                "bag_time_ns", "header_time_ns", "frame_id",
                "names", "positions_rad",
                "velocities_rad_s", "efforts"
            ],

            "lidar": [
                "bag_time_ns", "header_time_ns", "frame_id",
                "angle_min", "angle_max", "angle_increment",
                "scan_time", "range_min", "range_max",
                "valid_count", "measured_min",
                "measured_mean", "measured_max"
            ],

            "tf": [
                "bag_time_ns", "header_time_ns",
                "parent_frame", "child_frame",
                "x", "y", "z",
                "rotation_yaw_rad"
            ],

            "amcl_pose": [
                "bag_time_ns", "header_time_ns", "frame_id",
                "x", "y", "yaw_rad",
                "covariance_x", "covariance_y",
                "covariance_yaw"
            ],

            "map": [
                "bag_time_ns", "header_time_ns", "frame_id",
                "width", "height", "resolution",
                "origin_x", "origin_y",
                "free_cells", "occupied_cells",
                "unknown_cells"
            ],

            "nav2_plan": [
                "bag_time_ns", "header_time_ns", "frame_id",
                "pose_count", "start_x", "start_y",
                "end_x", "end_y", "path_length_m"
            ],
        }

        for topic, name in selected.items():
            if topic in topic_types:
                writers[topic] = make_csv(
                    stack, output, name, fields[name]
                )

        while reader.has_next():

            topic, raw_data, bag_time = reader.read_next()

            counts[topic] = counts.get(topic, 0) + 1

            if topic not in writers:
                continue

            try:
                msg_type = get_message(topic_types[topic])
                msg = deserialize_message(raw_data, msg_type)

                row = {"bag_time_ns": bag_time}

                if topic == "/diff_drive_controller/odom":

                    p = msg.pose.pose
                    v = msg.twist.twist
                    c = msg.pose.covariance

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "child_frame_id": msg.child_frame_id,
                        "x": p.position.x,
                        "y": p.position.y,
                        "z": p.position.z,
                        "yaw_rad": get_yaw(p.orientation),
                        "linear_x": v.linear.x,
                        "linear_y": v.linear.y,
                        "linear_z": v.linear.z,
                        "angular_x": v.angular.x,
                        "angular_y": v.angular.y,
                        "angular_z": v.angular.z,
                        "covariance_x": c[0],
                        "covariance_y": c[7],
                        "covariance_yaw": c[35],
                    })

                elif topic == "/diff_drive_controller/cmd_vel":

                    t = msg.twist

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "linear_x": t.linear.x,
                        "linear_y": t.linear.y,
                        "linear_z": t.linear.z,
                        "angular_x": t.angular.x,
                        "angular_y": t.angular.y,
                        "angular_z": t.angular.z,
                    })

                elif topic == "/joint_states":

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "names": json_array(msg.name),
                        "positions_rad": json_array(msg.position),
                        "velocities_rad_s": json_array(msg.velocity),
                        "efforts": json_array(msg.effort),
                    })

                elif topic == "/scan":

                    ranges = np.asarray(msg.ranges, dtype=float)
                    valid = ranges[
                        np.isfinite(ranges)
                        & (ranges >= msg.range_min)
                        & (ranges <= msg.range_max)
                    ]

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "angle_min": msg.angle_min,
                        "angle_max": msg.angle_max,
                        "angle_increment": msg.angle_increment,
                        "scan_time": msg.scan_time,
                        "range_min": msg.range_min,
                        "range_max": msg.range_max,
                        "valid_count": len(valid),
                        "measured_min": float(valid.min()) if len(valid) else "",
                        "measured_mean": float(valid.mean()) if len(valid) else "",
                        "measured_max": float(valid.max()) if len(valid) else "",
                    })

                elif topic == "/tf":

                    for transform in msg.transforms:

                        t = transform.transform
                        q = t.rotation

                        writers[topic].writerow({
                            "bag_time_ns": bag_time,
                            "header_time_ns": stamp_ns(transform.header.stamp),
                            "parent_frame": transform.header.frame_id,
                            "child_frame": transform.child_frame_id,
                            "x": t.translation.x,
                            "y": t.translation.y,
                            "z": t.translation.z,
                            "rotation_yaw_rad": get_yaw(q),
                        })

                    continue

                elif topic == "/amcl_pose":

                    p = msg.pose.pose
                    c = msg.pose.covariance

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "x": p.position.x,
                        "y": p.position.y,
                        "yaw_rad": get_yaw(p.orientation),
                        "covariance_x": c[0],
                        "covariance_y": c[7],
                        "covariance_yaw": c[35],
                    })

                elif topic == "/map":

                    data = np.asarray(msg.data)

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "width": msg.info.width,
                        "height": msg.info.height,
                        "resolution": msg.info.resolution,
                        "origin_x": msg.info.origin.position.x,
                        "origin_y": msg.info.origin.position.y,
                        "free_cells": int(np.sum(data == 0)),
                        "occupied_cells": int(np.sum(data > 0)),
                        "unknown_cells": int(np.sum(data < 0)),
                    })

                elif topic == "/plan":

                    poses = msg.poses
                    length = 0.0

                    for a, b in zip(poses, poses[1:]):
                        dx = b.pose.position.x - a.pose.position.x
                        dy = b.pose.position.y - a.pose.position.y
                        length += math.hypot(dx, dy)

                    first = poses[0].pose.position if poses else None
                    last = poses[-1].pose.position if poses else None

                    row.update({
                        "header_time_ns": stamp_ns(msg.header.stamp),
                        "frame_id": msg.header.frame_id,
                        "pose_count": len(poses),
                        "start_x": first.x if first else "",
                        "start_y": first.y if first else "",
                        "end_x": last.x if last else "",
                        "end_y": last.y if last else "",
                        "path_length_m": length,
                    })

                writers[topic].writerow(row)

            except Exception as exc:
                errors[topic] = errors.get(topic, 0) + 1
                if errors[topic] <= 3:
                    print(f"DECODE WARNING {topic}: {exc}")

    summary["message_counts"] = counts
    summary["decode_errors"] = errors

    report_path = ROOT / "reports" / f"{label}_extraction.json"
    report_path.write_text(json.dumps(summary, indent=2))

    print(f"Completed: {label}")
    print(f"Topics counted: {len(counts)}")
    print(f"Decode errors: {sum(errors.values())}")
    print(f"Output: {output}")

    return summary


def main():

    results = {}

    for label, path in BAGS.items():
        results[label] = extract_bag(label, path)

    report = ROOT / "reports" / "batch_extraction_summary.json"
    report.write_text(json.dumps(results, indent=2))

    print("\n===== BATCH EXTRACTION FINISHED =====")
    print(f"Combined report: {report}")


if __name__ == "__main__":
    main()
