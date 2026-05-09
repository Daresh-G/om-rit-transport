import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.models import db, User
from werkzeug.security import generate_password_hash

def add_users():
    app = create_app()
    with app.app_context():
        if not User.query.filter_by(username='driver1').first():
            driver = User(
                username='driver1',
                password=generate_password_hash('driver123'),
                role='driver',
                full_name='Test Driver'
            )
            db.session.add(driver)
            print("Added driver1")

        if not User.query.filter_by(username='student1').first():
            student = User(
                username='student1',
                password=generate_password_hash('student123'),
                role='student',
                full_name='Test Student',
                bus_number='R01'
            )
            db.session.add(student)
            print("Added student1")

        db.session.commit()

if __name__ == "__main__":
    add_users()
