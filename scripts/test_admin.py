import requests
import time

AUTH_URL = "http://127.0.0.1:5000/api/auth"
ADMIN_URL = "http://127.0.0.1:5000/api/admin"

def test_admin_api():
    session = requests.Session()

    # 1. Login as Admin
    print("Logging in as Admin...")
    r = session.post(f"{AUTH_URL}/login", json={"username": "admin", "password": "admin123"})
    if r.status_code != 200:
        print("Login failed")
        return

    # 2. Get Routes
    print("\nGetting Routes...")
    r = session.get(f"{ADMIN_URL}/routes")
    print(f"Status: {r.status_code}, Routes count: {len(r.json())}")

    # 3. Add a new route
    print("\nAdding a test route...")
    new_route = {"id": "TEST01", "name": "Test Route", "start_time": "08:00"}
    r = session.post(f"{ADMIN_URL}/routes", json=new_route)
    print(f"Status: {r.status_code}, Response: {r.json()}")

    # 4. Verify Route Added
    print("\nVerifying route added...")
    r = session.get(f"{ADMIN_URL}/routes")
    routes = r.json()
    if any(route['id'] == 'TEST01' for route in routes):
        print("Test Route Found!")
    else:
        print("Test Route Not Found!")

    # 5. Get Users
    print("\nGetting Users...")
    r = session.get(f"{ADMIN_URL}/users")
    print(f"Status: {r.status_code}, Users count: {len(r.json())}")

    # 6. Test unauthorized access
    print("\nTesting unauthorized access (logging out then trying)...")
    session.post(f"{AUTH_URL}/logout")
    r = session.get(f"{ADMIN_URL}/routes")
    print(f"Status: {r.status_code} (Expected 403)")

    if r.status_code == 403:
        print("\nAdmin API Verification Successful!")
    else:
        print("\nAdmin API Verification Failed!")

if __name__ == "__main__":
    test_admin_api()
