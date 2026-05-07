import requests
import time
import sys
import os

# Add parent dir to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

BASE_URL = "http://127.0.0.1:5000/api"

def verify_system():
    print("=== STARTING FULL SYSTEM VERIFICATION ===")

    # Setup test users
    print("\nSetting up test users...")
    requests.post(f"{BASE_URL}/auth/register", json={
        "username": "driver_v", "password": "password123", "role": "driver", "full_name": "Test Driver", "bus_number": "TN-01-AB-R01"
    })
    requests.post(f"{BASE_URL}/auth/register", json={
        "username": "student_v", "password": "password123", "role": "student", "full_name": "Test Student", "bus_number": "TN-01-AB-R01"
    })

    # 1. Driver Logs In and Starts Trip
    driver_sess = requests.Session()
    print("\nStep 1: Driver Login & GPS Broadcast")
    driver_sess.post(f"{BASE_URL}/auth/login", json={"username": "driver_v", "password": "password123"})
    r = driver_sess.post(f"{BASE_URL}/tracking/update_location", json={
        "bus_id": "TN-01-AB-R01", "lat": 13.1, "lng": 80.1, "speed": 40
    })
    print(f"Driver Update Status: {r.status_code}")

    # 2. Student Checks ETA
    print("\nStep 2: Student Checking ETA")
    r = requests.get(f"{BASE_URL}/tracking/eta/TN-01-AB-R01")
    eta_data = r.json()
    print(f"Student ETA: {eta_data.get('eta_minutes')} mins, Dist: {eta_data.get('distance_km')} km")

    # 3. AI Face Attendance
    print("\nStep 3: Simulating AI Face Attendance Scan")
    from app.tasks import mark_attendance
    from app import create_app
    app = create_app()
    with app.app_context():
        from app.models import User
        u = User.query.filter_by(username='student_v').first()
        success, msg = mark_attendance(u.id, "TN-01-AB-R01")
        print(f"Attendance Mark Result: {success}, {msg}")

    # 4. SOS Trigger
    print("\nStep 4: Student Triggers SOS")
    student_sess = requests.Session()
    student_sess.post(f"{BASE_URL}/auth/login", json={"username": "student_v", "password": "password123"})
    r = student_sess.post(f"{BASE_URL}/tracking/sos", json={"lat": 13.1, "lng": 80.1, "message": "Verification SOS"})
    sos_id = r.json().get('sos_id')
    print(f"SOS Triggered: {sos_id}")

    # 5. Admin Monitor
    print("\nStep 5: Admin Overview")
    admin_sess = requests.Session()
    admin_sess.post(f"{BASE_URL}/auth/login", json={"username": "admin", "password": "admin123"})

    r_sos = admin_sess.get(f"{BASE_URL}/admin/sos")
    r_buses = admin_sess.get(f"{BASE_URL}/admin/buses")

    print(f"Active SOS count: {len(r_sos.json())}")
    active_buses = [b for b in r_buses.json() if b['status'] == 'online']
    print(f"Online buses count: {len(active_buses)}")

    print("\n=== SYSTEM VERIFICATION COMPLETE ===")
    if len(active_buses) > 0 and len(r_sos.json()) > 0:
        print("FINAL RESULT: SYSTEM HEALTHY")
    else:
        print("FINAL RESULT: INCOMPLETE INTEGRATION")

if __name__ == "__main__":
    verify_system()
