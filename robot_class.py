"""Small object-oriented model of robot state and battery use."""
import math


class Robot:
    MOVE_COST = 5  # illustrative percentage points per meter

    def __init__(self, name, battery_level=100):
        if not math.isfinite(battery_level) or not 0 <= battery_level <= 100:
            raise ValueError("Battery level must be finite and between 0 and 100")
        self.name = name
        self.battery_level = battery_level
        self.status = "Idle" if battery_level > 0 else "Shutdown"
        print(f"{self.name} online with {self.battery_level}% battery.")

    def status_report(self):
        return f"[{self.name}] Status: {self.status} | Battery: {self.battery_level}%"

    def move(self, distance):
        """Illustrative movement; reject requests exceeding available energy."""
        if not math.isfinite(distance) or distance <= 0:
            raise ValueError("Distance must be finite and positive")
        cost = distance * self.MOVE_COST
        if self.battery_level < 10 or cost > self.battery_level:
            self.status = "Shutdown" if self.battery_level == 0 else "Low Battery"
            print(f"{self.name}: insufficient battery for requested movement.")
            return False
        self.battery_level -= cost
        self.status = "Shutdown" if self.battery_level == 0 else "Moving"
        print(f"{self.name} moved {distance} meters (toy model).")
        return True

    def charge(self):
        self.status = "Charging"
        self.battery_level = 100
        self.status = "Idle"
        print(f"{self.name} fully charged.")


if __name__ == "__main__":
    my_robot = Robot("Scout")
    security_bot = Robot("SecBot", battery_level=50)
    print(my_robot.status_report())
    my_robot.move(10)
    print(my_robot.status_report())
    print("---")
    print(security_bot.status_report())
    security_bot.move(10)  # exact exhaustion in the toy model
    print(security_bot.status_report())
    security_bot.charge()
    print(security_bot.status_report())
