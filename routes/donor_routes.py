from flask import Blueprint
from controllers.donor_controller import DonorController
from utils.helpers import token_required

donor_bp = Blueprint('donor_routes', __name__)

# Search is public
donor_bp.route('/search', methods=['GET'])(DonorController.search)

# Register & Update are protected routes
@donor_bp.route('/register', methods=['POST'])
@token_required
def register_donor(current_user_id):
    return DonorController.register(current_user_id)

@donor_bp.route('/update', methods=['PUT'])
@token_required
def update_donor(current_user_id):
    return DonorController.update(current_user_id)

@donor_bp.route('/availability', methods=['PATCH'])
@token_required
def update_availability(current_user_id):
    return DonorController.update_availability(current_user_id)
