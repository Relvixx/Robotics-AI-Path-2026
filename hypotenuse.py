"""Introductory robotics math exercise: Euclidean distance."""
import numpy as np


def hypotenuse(side_a, side_b):
    """Return the hypotenuse for two perpendicular components."""
    return float(np.hypot(side_a, side_b))


if __name__ == "__main__":
    side_a, side_b = 30.0, 40.0
    result = hypotenuse(side_a, side_b)
    print("--- Robotics Math Check ---")
    print(f"Side A: {side_a}")
    print(f"Side B: {side_b}")
    print(f"Hypotenuse: {result}")
    if not np.isclose(result, 50.0):
        raise SystemExit("ERROR: unexpected calculation result.")
    print("SUCCESS: NumPy is installed and the triangle check passes.")
