from flask import Blueprint, jsonify, request
from app.services.user_service import get_users, create_user

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/', methods=['GET'])
def list_users():
    users = get_users()
    return jsonify(users), 200

@user_bp.route('/', methods=['POST'])
def add_user():
    data = request.json
    new_user = create_user(data)
    return jsonify(new_user), 201
