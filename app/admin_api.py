from flask import Blueprint, request, jsonify, session
from app.models import db, User, Route, Stop, Bus, SOS
from functools import wraps

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('role') != 'admin':
            return jsonify({"error": "Admin access required"}), 403
        return f(*args, **kwargs)
    return decorated_function

# User Management
@admin_bp.route('/users', methods=['GET'])
@admin_required
def get_users():
    role = request.args.get('role')
    query = User.query
    if role:
        query = query.filter_by(role=role)
    users = query.all()
    return jsonify([{
        "id": u.id, "username": u.username, "role": u.role, "full_name": u.full_name,
        "roll_number": u.roll_number, "bus_number": u.bus_number
    } for u in users]), 200

@admin_bp.route('/users/<int:user_id>', methods=['DELETE'])
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted"}), 200

# Route Management
@admin_bp.route('/routes', methods=['GET'])
@admin_required
def get_routes():
    routes = Route.query.all()
    return jsonify([{
        "id": r.id, "name": r.name, "start_time": r.start_time
    } for r in routes]), 200

@admin_bp.route('/routes', methods=['POST'])
@admin_required
def add_route():
    data = request.json
    new_route = Route(
        id=data.get('id'),
        name=data.get('name'),
        start_time=data.get('start_time'),
        lat=data.get('lat'),
        lng=data.get('lng'),
        color=data.get('color')
    )
    db.session.add(new_route)
    db.session.commit()
    return jsonify({"message": "Route added"}), 201

# Bus Monitoring
@admin_bp.route('/buses', methods=['GET'])
@admin_required
def get_buses():
    buses = Bus.query.all()
    return jsonify([{
        "id": b.id, "route_id": b.route_id, "status": b.status,
        "lat": b.current_lat, "lng": b.current_lng, "speed": b.speed,
        "pax_count": b.pax_count
    } for b in buses]), 200

# SOS Alerts
@admin_bp.route('/sos', methods=['GET'])
@admin_required
def get_sos():
    sos_alerts = SOS.query.filter_by(status='active').all()
    return jsonify([{
        "id": s.id, "user_id": s.user_id, "bus_id": s.bus_id,
        "timestamp": s.timestamp.isoformat(), "lat": s.lat, "lng": s.lng,
        "message": s.message
    } for s in sos_alerts]), 200
