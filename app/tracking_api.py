from flask import Blueprint, request, jsonify, session
from app.models import db, Bus, Route, Stop
from datetime import datetime
import math

tracking_bp = Blueprint('tracking', __name__)

def haversine(lat1, lon1, lat2, lon2):
    R = 6371 # Earth radius in km
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)
    a = math.sin(dLat / 2) * math.sin(dLat / 2) + \
        math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * \
        math.sin(dLon / 2) * math.sin(dLon / 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

@tracking_bp.route('/update_location', methods=['POST'])
def update_location():
    if session.get('role') != 'driver':
        return jsonify({"error": "Driver access required"}), 403

    data = request.json
    bus_id = data.get('bus_id')
    lat = data.get('lat')
    lng = data.get('lng')
    speed = data.get('speed', 0)

    bus = Bus.query.get(bus_id)
    if not bus:
        return jsonify({"error": "Bus not found"}), 404

    bus.current_lat = lat
    bus.current_lng = lng
    bus.speed = speed
    bus.last_updated = datetime.utcnow()
    bus.status = 'online'

    db.session.commit()
    return jsonify({"message": "Location updated"}), 200

@tracking_bp.route('/eta/<string:bus_id>', methods=['GET'])
def get_eta(bus_id):
    bus = Bus.query.get_or_404(bus_id)
    if not bus.current_lat or not bus.current_lng:
        return jsonify({"error": "Location data unavailable"}), 404

    route = Route.query.get(bus.route_id)
    # Target RIT Campus (Approx location for demo if not specified in Stop)
    # Let's find the last stop (RIT Campus) for this route
    dest_stop = Stop.query.filter_by(route_id=bus.route_id).order_by(Stop.order.desc()).first()

    if not dest_stop:
        return jsonify({"error": "Destination stop not found"}), 404

    # RIT Campus Destination (Chennai)
    dest_lat, dest_lng = 13.0087, 80.0051

    distance = haversine(bus.current_lat, bus.current_lng, dest_lat, dest_lng)

    # Simple ETA calculation: distance / speed (km/h)
    # If speed is 0, assume average 30km/h
    calc_speed = bus.speed if bus.speed > 5 else 30
    eta_hours = distance / calc_speed
    eta_minutes = round(eta_hours * 60)

    return jsonify({
        "bus_id": bus.id,
        "distance_km": round(distance, 2),
        "eta_minutes": eta_minutes,
        "status": bus.status
    }), 200

@tracking_bp.route('/live_buses', methods=['GET'])
def live_buses():
    buses = Bus.query.filter(Bus.status != 'offline').all()
    return jsonify([{
        "id": b.id, "route_id": b.route_id, "lat": b.current_lat,
        "lng": b.current_lng, "speed": b.speed, "status": b.status
    } for b in buses]), 200
