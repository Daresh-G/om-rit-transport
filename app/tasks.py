from app.models import db, Attendance, AttendanceArchive, User, Bus
from datetime import datetime, date
import logging

def mark_attendance(user_id, bus_id, lat=None, lng=None, confidence=1.0):
    """Marks attendance once per day for a user."""
    today = date.today()

    # Check if already marked today
    existing = Attendance.query.filter(
        Attendance.user_id == user_id,
        db.func.date(Attendance.timestamp) == today
    ).first()

    if existing:
        return False, "Attendance already marked for today"

    new_attendance = Attendance(
        user_id=user_id,
        bus_id=bus_id,
        lat=lat,
        lng=lng,
        confidence=confidence
    )

    db.session.add(new_attendance)
    db.session.commit()
    return True, "Attendance marked successfully"

def midnight_reset():
    """Archives daily attendance and clears the active table."""
    try:
        active_records = Attendance.query.all()

        for record in active_records:
            archive = AttendanceArchive(
                user_id=record.user_id,
                bus_id=record.bus_id,
                timestamp=record.timestamp,
                lat=record.lat,
                lng=record.lng,
                confidence=record.confidence
            )
            db.session.add(archive)
            db.session.delete(record)

        db.session.commit()
        return True, len(active_records)
    except Exception as e:
        db.session.rollback()
        logging.error(f"Midnight reset failed: {e}")
        return False, 0
