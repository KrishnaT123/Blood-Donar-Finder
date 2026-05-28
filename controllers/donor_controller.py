from flask import request, jsonify
from services.donor_service import DonorService

class DonorController:
    @staticmethod
    def register(current_user_id):
        data = request.json
        name = data.get('name')
        blood_group = data.get('blood_group')
        location = data.get('location')
        contact = data.get('contact')
        
        response, status_code = DonorService.register_donor(current_user_id, name, blood_group, location, contact)
        return jsonify(response), status_code

    @staticmethod
    def search():
        blood_group = request.args.get('blood_group')
        location = request.args.get('location')
        
        response, status_code = DonorService.search_donors(blood_group, location)
        return jsonify(response), status_code

    @staticmethod
    def update(current_user_id):
        data = request.json
        name = data.get('name')
        blood_group = data.get('blood_group')
        location = data.get('location')
        contact = data.get('contact')
        
        response, status_code = DonorService.update_donor(current_user_id, name, blood_group, location, contact)
        return jsonify(response), status_code

    @staticmethod
    def update_availability(current_user_id):
        data = request.json
        is_available = data.get('is_available')
        
        response, status_code = DonorService.update_availability(current_user_id, is_available)
        return jsonify(response), status_code
