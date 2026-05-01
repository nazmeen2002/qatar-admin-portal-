from flask import Blueprint, request, jsonify
from models import Admin
from extensions import db, bcrypt

from flask_jwt_extended import create_access_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.json

    # Validation
    if not all([data.get('full_name'), data.get('email'), data.get('password'), data.get('confirm_password')]):
        return jsonify({"error": "All fields required"}), 400

    if data['password'] != data['confirm_password']:
        return jsonify({"error": "Passwords do not match"}), 400

    if len(data['password']) < 8:
        return jsonify({"error": "Password must be at least 8 characters"}), 400

    # Check existing user
    if Admin.query.filter_by(email=data['email']).first():
        return jsonify({"error": "Account already exists"}), 400

    # Hash password
    hashed_pw = bcrypt.generate_password_hash(data['password']).decode('utf-8')

    new_admin = Admin(
        full_name=data['full_name'],
        email=data['email'],
        password=hashed_pw
    )

    db.session.add(new_admin)
    db.session.commit()

    return jsonify({"message": "Signup successful"})

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json

    # Check fields
    if not data.get('email') or not data.get('password'):
        return jsonify({"error": "Email and password required"}), 400

    user = Admin.query.filter_by(email=data['email']).first()

    # Generic error (important requirement)
    if not user or not bcrypt.check_password_hash(user.password, data['password']):
        return jsonify({"error": "Invalid email or password"}), 401

    # Create JWT token
    token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful",
        "token": token
    })