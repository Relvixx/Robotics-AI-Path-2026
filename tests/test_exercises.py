import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest

from hypotenuse import hypotenuse
from inheritance_demo import Drone, FleetManager, TransitBot
from lidar_processing import clean_scan, generate_scan, summarize_scan
from robot_class import Robot


ROOT = Path(__file__).resolve().parents[1]


class MathAndRangeTests(unittest.TestCase):
    def test_hypotenuse(self):
        self.assertEqual(hypotenuse(30, 40), 50)
        self.assertEqual(hypotenuse(0, 5), 5)

    def test_invalid_ranges_are_removed(self):
        values = [3.0, float("inf"), -float("inf"), 0, -1, float("nan"), 1.0]
        self.assertEqual(clean_scan(values), [3.0, 1.0])

    def test_summary_min_max_mean(self):
        result = summarize_scan([3.0, 7.0, float("inf"), 2.0])
        self.assertEqual(result["valid_count"], 3)
        self.assertEqual(result["min_reading"], 2)
        self.assertEqual(result["max_reading"], 7)
        self.assertEqual(result["mean_reading"], 4)

    def test_empty_scan(self):
        result = summarize_scan([0, float("nan")])
        self.assertEqual(result["valid_count"], 0)
        for field in ("min_reading", "max_reading", "mean_reading"):
            self.assertIsNone(result[field])

    def test_seeded_samples(self):
        readings = generate_scan()
        self.assertEqual(len(readings), 360)
        self.assertEqual(readings, generate_scan())
        self.assertEqual(summarize_scan(readings)["valid_count"], 357)


class RobotModelTests(unittest.TestCase):
    def setUp(self):
        self.stdout = io.StringIO()
        self.redirect = contextlib.redirect_stdout(self.stdout)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)

    def test_distance_cost(self):
        bot = Robot("Test", 50)
        self.assertTrue(bot.move(2))
        self.assertEqual(bot.battery_level, 40)
        self.assertEqual(bot.status, "Moving")

    def test_exact_exhaustion_and_charge(self):
        bot = Robot("Test", 50)
        self.assertTrue(bot.move(10))
        self.assertEqual(bot.battery_level, 0)
        self.assertEqual(bot.status, "Shutdown")
        self.assertFalse(bot.move(1))
        bot.charge()
        self.assertEqual(bot.battery_level, 100)
        self.assertEqual(bot.status, "Idle")

    def test_insufficient_battery(self):
        bot = Robot("Test", 20)
        self.assertFalse(bot.move(5))
        self.assertEqual(bot.battery_level, 20)
        self.assertEqual(bot.status, "Low Battery")

    def test_invalid_input_does_not_increase_battery(self):
        bot = Robot("Test", 20)
        for distance in (-1, 0, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                bot.move(distance)
        self.assertEqual(bot.battery_level, 20)

    def test_invalid_initial_battery(self):
        for battery in (-1, 101, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                Robot("Test", battery)

    def test_drone_rejects_invalid_or_unaffordable_altitude(self):
        drone = Drone("Test", battery_level=20, max_altitude=500)
        for height in (-1, 501, 200, float("nan")):
            self.assertFalse(drone.fly(height))
        self.assertEqual(drone.altitude, 0)
        self.assertEqual(drone.battery_level, 20)

    def test_drone_flight_and_status(self):
        drone = Drone("Test", battery_level=80, max_altitude=100)
        self.assertTrue(drone.fly(50))
        self.assertEqual(drone.altitude, 50)
        self.assertEqual(drone.battery_level, 70)
        self.assertIn("Flying", drone.status_report())
        self.assertTrue(drone.fly(0))
        self.assertEqual(drone.status, "Idle")

    def test_route_request_requires_map(self):
        bot = TransitBot("Test", routes_loaded=False)
        self.assertFalse(bot.calculate_route("A", "B"))
        self.assertEqual(bot.battery_level, 100)
        bot.routes_loaded = True
        self.assertTrue(bot.calculate_route("A", "B"))
        self.assertEqual(bot.battery_level, 98)

    def test_fleet_dispatch(self):
        fleet = FleetManager()
        drone = Drone("Scout", battery_level=80)
        bot = TransitBot("Transit")
        fleet.add_robot(drone)
        fleet.add_robot(bot)
        fleet.run_tasks()
        self.assertEqual(drone.altitude, 50)
        self.assertEqual(bot.status, "Route Requested")


class ScaffoldTests(unittest.TestCase):
    def run_scaffold(self, cwd, *args, input_text=None):
        return subprocess.run(
            ["bash", str(ROOT / "setup_project.sh"), *args],
            cwd=cwd, text=True, input=input_text, capture_output=True,
        )

    def test_create_scaffold_and_preserve_existing_readme(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_scaffold(tmp, "RobotLab")
            self.assertEqual(result.returncode, 0, result.stderr)
            project = Path(tmp) / "RobotLab"
            for folder in ("src", "include", "config"):
                self.assertTrue((project / folder).is_dir())
            readme = project / "README.md"
            self.assertTrue(readme.read_text().startswith("# RobotLab"))
            readme.write_text("Existing content")
            result = self.run_scaffold(tmp, "RobotLab")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(readme.read_text(), "Existing content")

    def test_reject_path_traversal_or_option(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("../outside", "/tmp/outside", "--help", "two words", ""):
                self.assertNotEqual(self.run_scaffold(tmp, name).returncode, 0)
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_interactive_prompt(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_scaffold(tmp, input_text="RobotLab\n")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(tmp) / "RobotLab" / "README.md").exists())


if __name__ == "__main__":
    unittest.main()
