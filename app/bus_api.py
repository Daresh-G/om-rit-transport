from flask import Blueprint, request, jsonify
from app.models import db, User, Bus
from app.ai_utils import identify_face
from app.tasks import mark_attendance
import numpy as np

bus_bp = Blueprint('bus', __name__)

@bus_bp.route('/scan_face', methods=['POST'])
def scan_face():
    """Endpoint for onboard bus AI camera to send detected face embeddings."""
    data = request.json
    bus_id = data.get('bus_id')
    captured_embedding = data.get('embedding') # List of 128 floats

    if not bus_id or not captured_embedding:
        return jsonify({"error": "Missing data"}), 400

    bus = Bus.query.get(bus_id)
    if not bus:
        return jsonify({"error": "Bus not found"}), 404

    # Get all students assigned to this bus or all students for recognition
    # For college transport, usually we check if the student belongs to this bus
    students = User.query.filter_by(role='student').all()
    known_users = [(s.id, s.face_embedding) for s in students if s.face_embedding]

    match_user_id = identify_face(captured_embedding, known_users)

    if match_user_id:
        success, msg = mark_attendance(match_user_id, bus_id, lat=bus.current_lat, lng=bus.current_lng)
        user = User.query.get(match_user_id)
        return jsonify({
            "status": "success" if success else "already_marked",
            "message": msg,
            "user_name": user.full_name
        }), 200
    else:
        return jsonify({"status": "unknown", "message": "Face not recognized"}), 404
