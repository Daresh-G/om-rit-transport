import requests
import time
import os

BASE_URL = "http://127.0.0.1:5000/api"

def test_sos():
    print("--- SOS System Test ---")

    # 0. Clean session for student
    student_session = requests.Session()

    # Register/Login student
    print("Logging in as student1...")
    # Student1 might not exist if we just seeded, let's register just in case or use one that exists
    # Seed only creates admin and routes. I'll register a student.
    student_session.post(f"{BASE_URL}/auth/register", json={
        "username": "student_test",
        "password": "password123",
        "full_name": "Emergency Test User",
        "role": "student"
    })

    r = student_session.post(f"{BASE_URL}/auth/login", json={
        "username": "student_test",
        "password": "password123"
    })

    if r.status_code != 200:
        print(f"FAILED: Student login failed: {r.text}")
        return

    # 1. Submit SOS
    print("Submitting SOS...")
    sos_payload = {
        "lat": 13.0827,
        "lng": 80.2707,
        "message": "URGENT: Broken window on R01",
        "bus_id": "TN-01-AB-R01"
    }
    r = student_session.post(f"{BASE_URL}/tracking/sos", json=sos_payload)
    if r.status_code != 201:
        print(f"FAILED: SOS submission failed: {r.text}")
        return

    sos_data = r.json()
    sos_id = sos_data.get('sos_id')
    print(f"SUCCESS: SOS {sos_id} submitted.")

    # 2. Login as Admin to verify
    admin_session = requests.Session()
    print("\nLogging in as admin...")
    r = admin_session.post(f"{BASE_URL}/auth/login", json={
        "username": "admin",
        "password": "admin123"
    })

    if r.status_code != 200:
        print(f"FAILED: Admin login failed: {r.text}")
        return

    # 3. Check SOS list
    print("Fetching SOS alerts for admin...")
    r = admin_session.get(f"{BASE_URL}/admin/sos")
    if r.status_code != 200:
        print(f"FAILED: Could not fetch SOS list: {r.text}")
        return

    alerts = r.json()
    # Check if our SOS is in the list
    my_alert = next((a for a in alerts if a['id'] == sos_id), None)

    if my_alert:
        print(f"SUCCESS: SOS {sos_id} found in admin dashboard.")
        print(f"Message: {my_alert['message']} at {my_alert['lat']}, {my_alert['lng']}")
    else:
        print(f"FAILED: SOS {sos_id} not found in admin list. Current list: {alerts}")
        return

    # 4. Resolve SOS
    print(f"Resolving SOS {sos_id}...")
    r = admin_session.post(f"{BASE_URL}/tracking/sos/{sos_id}/resolve")
    if r.status_code == 200:
        print("SUCCESS: SOS resolved.")
    else:
        print(f"FAILED: Resolution failed: {r.text}")
        return

    # 5. Verify it's gone from active list
    r = admin_session.get(f"{BASE_URL}/admin/sos")
    alerts = r.json()
    if any(a['id'] == sos_id for a in alerts):
        print("FAILED: SOS still active after resolution.")
    else:
        print("SUCCESS: SOS verified as resolved/inactive.")
        print("\n--- ALL SOS TESTS PASSED ---")

if __name__ == "__main__":
    test_sos()
