import requests
import time

BASE_URL = "http://127.0.0.1:5000/api/auth"

def test_auth():
    # Wait for server to start
    time.sleep(2)

    # 1. Test Login with Seed Admin
    print("Testing Admin Login...")
    payload = {"username": "admin", "password": "admin123"}
    r = requests.post(f"{BASE_URL}/login", json=payload)
    print(f"Status: {r.status_code}, Response: {r.json()}")

    if r.status_code != 200:
        print("Admin Login Failed")
        return

    # 2. Test Registration
    print("\nTesting Student Registration...")
    student_payload = {
        "username": "student1",
        "password": "password123",
        "role": "student",
        "full_name": "Test Student",
        "roll_number": "RIT001"
    }
    r = requests.post(f"{BASE_URL}/register", json=student_payload)
    print(f"Status: {r.status_code}, Response: {r.json()}")

    # 3. Test Student Login
    print("\nTesting Student Login...")
    r = requests.post(f"{BASE_URL}/login", json={"username": "student1", "password": "password123"})
    print(f"Status: {r.status_code}, Response: {r.json()}")

    if r.status_code == 200:
        print("\nAuthentication Verification Successful!")
    else:
        print("\nAuthentication Verification Failed!")

if __name__ == "__main__":
    test_auth()
