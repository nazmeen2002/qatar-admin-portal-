from flask import Blueprint, request, jsonify
from models import Opportunity
from extensions import db
from flask_jwt_extended import jwt_required, get_jwt_identity

opp_bp = Blueprint('opportunity', __name__)

# TEST ROUTE (VERY IMPORTANT)
@opp_bp.route('/test', methods=['GET'])
def test():
    return {"message": "Opportunity route working"}

# ADD OPPORTUNITY
@opp_bp.route('/add', methods=['POST'])
@jwt_required()
def add_opportunity():
    data = request.json
    user_id = get_jwt_identity()

    required_fields = [
        'name', 'duration', 'start_date',
        'description', 'skills',
        'category', 'future_opportunities'
    ]

    for field in required_fields:
        if not data.get(field):
            return jsonify({"error": f"{field} is required"}), 400

    new_opp = Opportunity(
        admin_id=user_id,
        name=data['name'],
        duration=data['duration'],
        start_date=data['start_date'],
        description=data['description'],
        skills=data['skills'],
        category=data['category'],
        future_opportunities=data['future_opportunities'],
        max_applicants=data.get('max_applicants')
    )

    db.session.add(new_opp)
    db.session.commit()

    return jsonify({"message": "Opportunity added successfully"})