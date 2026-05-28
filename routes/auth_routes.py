from flask import Blueprint
from controllers.auth_controller import AuthController
from utils.helpers import token_required

auth_bp = Blueprint('auth_routes', __name__)

auth_bp.route('/register', methods=['POST'])(AuthController.register)
auth_bp.route('/login', methods=['POST'])(AuthController.login)

@auth_bp.route('/user', methods=['GET'])
@token_required
def get_user(current_user_id):
    return AuthController.get_user(current_user_id)

@auth_bp.route('/user', methods=['PUT'])
@token_required
def update_user(current_user_id):
    return AuthController.update_user(current_user_id)
