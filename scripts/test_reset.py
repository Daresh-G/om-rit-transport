from app import create_app
from app.models import db, Attendance, User, Bus
from app.tasks import midnight_reset, mark_attendance
import os

def test_reset():
    app = create_app()
    with app.app_context():
        # 1. Create some dummy attendance records
        print("Creating dummy attendance records...")
        user = User.query.first()
        bus = Bus.query.first()

        if not user or not bus:
            print("FAILED: Need at least one user and bus in DB.")
            return

        # Mark attendance for today
        success, msg = mark_attendance(user.id, bus.id)
        print(f"Mark Attendance: {success}, {msg}")

        count_before = Attendance.query.count()
        print(f"Attendance count before reset: {count_before}")

        if count_before == 0:
            print("FAILED: No attendance records created.")
            return

        # 2. Trigger Reset
        print("\nTriggering Midnight Reset...")
        success, count = midnight_reset()
        print(f"Reset Result: {success}, {count} records handled.")

        # 3. Verify
        count_after = Attendance.query.count()
        print(f"Attendance count after reset: {count_after}")

        from app.models import AttendanceArchive
        archive_count = AttendanceArchive.query.count()
        print(f"Archive count: {archive_count}")

        if count_after == 0 and archive_count > 0:
            print("\nSUCCESS: Midnight Reset Logic Verified.")
        else:
            print("\nFAILED: Verification failed.")

if __name__ == "__main__":
    test_reset()
