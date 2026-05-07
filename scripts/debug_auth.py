from app import create_app
from app.models import User
from werkzeug.security import check_password_hash

app = create_app()
with app.app_context():
    user = User.query.filter_by(username='admin').first()
    if user:
        print(f"Found admin user: {user.username}, Role: {user.role}")
        print(f"Password Hash: {user.password}")
        match = check_password_hash(user.password, 'admin123')
        print(f"Password 'admin123' match: {match}")
    else:
        print("Admin user not found!")
