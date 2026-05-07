import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.models import db, Attendance, AttendanceArchive, User, Bus
from app.tasks import mark_attendance, midnight_reset

def test_attendance_reset():
    app = create_app()
    with app.app_context():
        print("Testing Attendance Logging...")
        # 1. Setup a test user and bus
        user = User.query.filter_by(username='student1').first()
        bus = Bus.query.first()

        if not user or not bus:
            print("Setup failed: user or bus not found")
            return

        # 2. Mark attendance
        success, msg = mark_attendance(user.id, bus.id)
        print(f"Mark 1: {success}, {msg}")

        # 3. Mark attendance again (should fail)
        success2, msg2 = mark_attendance(user.id, bus.id)
        print(f"Mark 2 (duplicate): {success2}, {msg2}")

        # 4. Verify in DB
        count = Attendance.query.filter_by(user_id=user.id).count()
        print(f"Active Attendance count: {count}")

        # 5. Test Midnight Reset
        print("\nTesting Midnight Reset...")
        reset_success, count_archived = midnight_reset()
        print(f"Reset: {reset_success}, Archived: {count_archived}")

        # 6. Verify Table Status
        active_count = Attendance.query.count()
        archive_count = AttendanceArchive.query.count()
        print(f"Active after reset: {active_count}")
        print(f"Archive after reset: {archive_count}")

        if success and not success2 and active_count == 0 and archive_count > 0:
            print("\nAttendance & Reset Verification Successful!")
        else:
            print("\nAttendance & Reset Verification Failed!")

if __name__ == "__main__":
    test_attendance_reset()
