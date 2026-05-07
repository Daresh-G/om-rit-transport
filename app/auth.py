from flask import Blueprint, request, jsonify, session
from app.models import db, User
from werkzeug.security import generate_password_hash, check_password_hash
import logging

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    role = data.get('role', 'student')
    full_name = data.get('full_name')

    if User.query.filter_by(username=username).first():
        return jsonify({"error": "User already exists"}), 400

    # Secure hashing always
    hashed_pw = generate_password_hash(password)

    new_user = User(
        username=username,
        password=hashed_pw,
        role=role,
        full_name=full_name,
        roll_number=data.get('roll_number'),
        department=data.get('department'),
        year=data.get('year'),
        bus_number=data.get('bus_number')
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()

    if user:
        # Strict hash check
        if user.password.startswith(('pbkdf2:', 'scrypt:', 'argon2:')):
            if check_password_hash(user.password, password):
                session.permanent = True
                session['user_id'] = user.id
                session['role'] = user.role
                return jsonify({
                    "message": "Login successful",
                    "role": user.role,
                    "user": {
                        "id": user.id,
                        "username": user.username,
                        "full_name": user.full_name,
                        "role": user.role
                    }
                }), 200

    return jsonify({"error": "Invalid credentials"}), 401

@auth_bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({"message": "Logged out"}), 200

@auth_bp.route('/me', methods=['GET'])
def me():
    if 'user_id' not in session:
        return jsonify({"error": "Not authenticated"}), 401

    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        return jsonify({"error": "User not found"}), 401

    return jsonify({
        "id": user.id,
        "username": user.username,
        "role": user.role,
        "full_name": user.full_name,
        "bus_number": user.bus_number
    }), 200
