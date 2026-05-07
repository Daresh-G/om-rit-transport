import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.models import db, Route, Stop, User, Bus

def verify():
    app = create_app()
    with app.app_context():
        user_count = User.query.count()
        route_count = Route.query.count()
        stop_count = Stop.query.count()
        bus_count = Bus.query.count()

        print(f"Users: {user_count}")
        print(f"Routes: {route_count}")
        print(f"Stops: {stop_count}")
        print(f"Buses: {bus_count}")

        if route_count >= 51:
            print("Verification Successful: At least 51 routes seeded.")
        else:
            print("Verification Failed: Less than 51 routes seeded.")

if __name__ == "__main__":
    verify()
