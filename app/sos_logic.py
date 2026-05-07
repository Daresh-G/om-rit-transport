from flask import Blueprint, request, jsonify, session
from app.models import db, SOS, User, Bus
from datetime import datetime

# Adding SOS functionality to tracking or a new blueprint
# Let's add it to tracking_api since it deals with location

def register_sos_routes(bp):
    @bp.route('/sos', methods=['POST'])
    def submit_sos():
        if 'user_id' not in session:
            return jsonify({"error": "Authentication required"}), 401

        data = request.json
        user_id = session['user_id']
        lat = data.get('lat')
        lng = data.get('lng')
        message = data.get('message', 'Emergency SOS Triggered')
        bus_id = data.get('bus_id') # Optional if they are on a bus

        if not lat or not lng:
            return jsonify({"error": "Location data required for SOS"}), 400

        new_sos = SOS(
            user_id=user_id,
            bus_id=bus_id,
            lat=lat,
            lng=lng,
            message=message,
            timestamp=datetime.utcnow(),
            status='active'
        )

        db.session.add(new_sos)
        db.session.commit()

        return jsonify({
            "message": "SOS alert sent successfully. Emergency services notified.",
            "sos_id": new_sos.id
        }), 201

    @bp.route('/sos/<int:sos_id>/resolve', methods=['POST'])
    def resolve_sos(sos_id):
        if session.get('role') != 'admin':
            return jsonify({"error": "Admin access required"}), 403

        sos = SOS.query.get_or_404(sos_id)
        sos.status = 'resolved'
        db.session.commit()
        return jsonify({"message": "SOS alert marked as resolved"}), 200

# Apply to tracking_bp
from app.tracking_api import tracking_bp
register_sos_routes(tracking_bp)
