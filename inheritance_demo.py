"""Educational inheritance and fleet dispatch; no real control or routing."""
import math

from robot_class import Robot


class Drone(Robot):
    def __init__(self, name, battery_level=100, max_altitude=100):
        if not math.isfinite(max_altitude) or max_altitude <= 0:
            raise ValueError("Maximum altitude must be finite and positive")
        super().__init__(name, battery_level)
        self.altitude = 0
        self.max_altitude = max_altitude
        print(f"Drone model online. Max altitude: {self.max_altitude}m")

    def fly(self, height):
        """Set a toy target altitude if its movement cost is affordable."""
        if not math.isfinite(height) or not 0 <= height <= self.max_altitude:
            print(f"{self.name}: invalid target altitude.")
            return False
        cost = abs(height - self.altitude) * 0.2
        if self.battery_level < 15 or cost > self.battery_level:
            print(f"{self.name}: insufficient battery for simulated flight.")
            return False
        self.altitude = height
        self.battery_level = max(0, self.battery_level - cost)
        self.status = "Shutdown" if self.battery_level == 0 else "Flying" if height else "Idle"
        print(f"{self.name}: simulated altitude {self.altitude} meters.")
        return True

    def status_report(self):
        return f"[{self.name}] Status: {self.status} | Battery: {self.battery_level:.1f}% | Alt: {self.altitude}m"


class TransitBot(Robot):
    def __init__(self, name, routes_loaded=True):
        super().__init__(name, battery_level=100)
        self.routes_loaded = routes_loaded

    def calculate_route(self, start_point, end_point):
        """Simulate a route request; no mapping or path planning is performed."""
        if self.battery_level < 10:
            print(f"{self.name}: battery too low for route request.")
            return False
        if not self.routes_loaded:
            print(f"{self.name}: no map data loaded.")
            return False
        self.battery_level -= 2
        self.status = "Route Requested"
        print(f"{self.name}: simulated request from {start_point} to {end_point}.")
        return True

    def status_report(self):
        return f"[{self.name}] Status: {self.status} | Battery: {self.battery_level}% | Routes: {self.routes_loaded}"


class FleetManager:
    def __init__(self):
        self.robots = []

    def add_robot(self, robot):
        self.robots.append(robot)

    def run_tasks(self):
        print("\n--- Fleet Task Execution ---")
        for bot in self.robots:
            if isinstance(bot, Drone):
                bot.fly(50)
            elif isinstance(bot, TransitBot):
                bot.calculate_route("Village Hub A", "City Station B")

    def fleet_status(self):
        print("\n--- Fleet Status Reports ---")
        for bot in self.robots:
            print(bot.status_report())


if __name__ == "__main__":
    scout = Drone("AeroScout", battery_level=80, max_altitude=500)
    routly_unit = TransitBot("Routly-Core")
    fleet = FleetManager()
    fleet.add_robot(scout)
    fleet.add_robot(routly_unit)
    fleet.run_tasks()
    fleet.fleet_status()
