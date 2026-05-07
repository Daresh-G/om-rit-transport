import requests
import time

AUTH_URL = "http://127.0.0.1:5000/api/auth"
TRACK_URL = "http://127.0.0.1:5000/api/tracking"

def test_tracking():
    session = requests.Session()

    # 1. Register a Driver
    print("Registering Driver...")
    driver_payload = {
        "username": "driver1",
        "password": "driver123",
        "role": "driver",
        "full_name": "Test Driver",
        "bus_number": "TN-01-AB-R01"
    }
    session.post(f"{AUTH_URL}/register", json=driver_payload)

    # 2. Login as Driver
    print("Logging in as Driver...")
    session.post(f"{AUTH_URL}/login", json={"username": "driver1", "password": "driver123"})

    # 3. Update Location (near Ennore)
    print("\nUpdating Driver Location...")
    update_payload = {
        "bus_id": "TN-01-AB-R01",
        "lat": 13.200,
        "lng": 80.250,
        "speed": 40
    }
    r = session.post(f"{TRACK_URL}/update_location", json=update_payload)
    print(f"Status: {r.status_code}, Response: {r.json()}")

    # 4. Get ETA
    print("\nGetting ETA for Student...")
    r = requests.get(f"{TRACK_URL}/eta/TN-01-AB-R01")
    print(f"Status: {r.status_code}, Response: {r.json()}")

    if r.status_code == 200 and 'eta_minutes' in r.json():
        print("\nTracking Verification Successful!")
    else:
        print("\nTracking Verification Failed!")

if __name__ == "__main__":
    test_tracking()
