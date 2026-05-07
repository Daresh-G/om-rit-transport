from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False) # admin, student, staff, driver
    roll_number = db.Column(db.String(20), unique=True, nullable=True)
    full_name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50), nullable=True)
    year = db.Column(db.String(10), nullable=True)
    bus_number = db.Column(db.String(10), nullable=True) # Assigned bus
    face_embedding = db.Column(db.PickleType, nullable=True)
    face_image_path = db.Column(db.String(200), nullable=True)

class Route(db.Model):
    id = db.Column(db.String(10), primary_key=True) # e.g., R01
    name = db.Column(db.String(100), nullable=False)
    start_time = db.Column(db.String(10), nullable=False)
    lat = db.Column(db.Float, nullable=True)
    lng = db.Column(db.Float, nullable=True)
    color = db.Column(db.String(7), nullable=True)

class Stop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    route_id = db.Column(db.String(10), db.ForeignKey('route.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    time = db.Column(db.String(10), nullable=False)
    order = db.Column(db.Integer, nullable=False)

class Bus(db.Model):
    id = db.Column(db.String(20), primary_key=True) # Bus Plate / Number
    route_id = db.Column(db.String(10), db.ForeignKey('route.id'), nullable=True)
    driver_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    current_lat = db.Column(db.Float, nullable=True)
    current_lng = db.Column(db.Float, nullable=True)
    speed = db.Column(db.Float, default=0.0)
    pax_count = db.Column(db.Integer, default=0)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='offline') # online, offline, early, regular, late
    parking_location = db.Column(db.String(100), nullable=True)

class Attendance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    bus_id = db.Column(db.String(20), db.ForeignKey('bus.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    lat = db.Column(db.Float, nullable=True)
    lng = db.Column(db.Float, nullable=True)
    confidence = db.Column(db.Float, nullable=True)

class AttendanceArchive(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    bus_id = db.Column(db.String(20), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False)
    lat = db.Column(db.Float, nullable=True)
    lng = db.Column(db.Float, nullable=True)
    confidence = db.Column(db.Float, nullable=True)

class SOS(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    bus_id = db.Column(db.String(20), db.ForeignKey('bus.id'), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    lat = db.Column(db.Float, nullable=False)
    lng = db.Column(db.Float, nullable=False)
    message = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(20), default='active') # active, resolved
