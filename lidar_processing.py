"""Process synthetic range readings; not a real LiDAR driver."""
import math

import numpy as np


def generate_scan(seed=42):
    """Generate 360 synthetic distance samples in meters with injected faults."""
    rng = np.random.default_rng(seed)
    readings = rng.uniform(0.2, 10.0, 360).tolist()
    readings[10] = float("inf")  # no return
    readings[50] = 0.0          # invalid range
    readings[100] = -1.5        # impossible range
    return readings


def clean_scan(readings):
    """Keep finite, strictly positive distances and preserve their order."""
    return [distance for distance in readings
            if math.isfinite(distance) and distance > 0]


def summarize_scan(readings, scan_id=101):
    """Return statistics for valid samples; None means no valid reading."""
    ranges = clean_scan(readings)
    return {
        "id": scan_id,
        "device_type": "Synthetic_LiDAR",
        "ranges": ranges,
        "valid_count": len(ranges),
        "min_reading": min(ranges) if ranges else None,
        "max_reading": max(ranges) if ranges else None,
        "mean_reading": sum(ranges) / len(ranges) if ranges else None,
    }


if __name__ == "__main__":
    raw_lidar_data = generate_scan()
    scan_summary = summarize_scan(raw_lidar_data)
    print(f"Original data length: {len(raw_lidar_data)}")
    print(f"Valid data length: {scan_summary['valid_count']}")
    print("--- Synthetic Scan Summary ---")
    print(f"Scan ID: {scan_summary['id']}")
    print(f"Closest obstacle: {scan_summary['min_reading']} meters")
    print(f"Farthest obstacle: {scan_summary['max_reading']} meters")
    print(f"Average distance: {scan_summary['mean_reading']} meters")
