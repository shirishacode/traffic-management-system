import random
import time
from utils import get_alternate_route
from datetime import datetime

class TrafficManagementSystem:
    def __init__(self):
        self.routes = {
            "Route A": 0,
            "Route B": 0,
            "Route C": 0,
        }

    def update_traffic_data(self):
        for route in self.routes:
            self.routes[route] = random.randint(10, 100)

    def detect_congestion(self):
        congested = {r: d for r, d in self.routes.items() if d > 70}
        return congested

    def suggest_routes(self):
        congested = self.detect_congestion()
        suggestions = {}
        for route in congested:
            suggestions[route] = get_alternate_route(route)
        return suggestions

    def view_traffic_status(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = f"\n[{timestamp}] Traffic Density (vehicles/km):\n"
        for route, density in self.routes.items():
            status += f"{route}: {density} vehicles/km\n"
        return status

    def log_traffic_history(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open('traffic_log.txt', 'a') as file:
            file.write(f"[{timestamp}] {self.routes}\n")
