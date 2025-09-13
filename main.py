from traffic_system import TrafficManagementSystem
import time

def main():
    system = TrafficManagementSystem()
    print("\n=== Real-Time Traffic Management System ===")
    print("Press Ctrl+C to stop simulation.\n")

    try:
        while True:
            system.update_traffic_data()
            print(system.view_traffic_status())

            congestion = system.detect_congestion()
            if congestion:
                print("⚠️ Congestion detected:")
                for route, density in congestion.items():
                    print(f" - {route}: {density} vehicles/km")

                suggestions = system.suggest_routes()
                for congested, alternate in suggestions.items():
                    print(f"   Suggestion: {congested} → {alternate}")
            else:
                print("✔️ All routes are running smoothly.")

            system.log_traffic_history()
            time.sleep(5) 

    except KeyboardInterrupt:
        print("\nSimulation stopped by user. Logs saved to traffic_log.txt")

if __name__ == "__main__":
    main()
