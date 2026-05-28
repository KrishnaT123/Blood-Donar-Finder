from flask import request, jsonify
from services.auth_service import AuthService

class AuthController:
    @staticmethod
    def register():
        data = request.json
        name = data.get('name')
        email = data.get('email')
        phone = data.get('phone')
        password = data.get('password')
        dob = data.get('dob')
        age = data.get('age')
        gender = data.get('gender')
        state = data.get('state')
        city = data.get('city')
        pincode = data.get('pincode')
        address = data.get('address')
        profile_image = data.get('profile_image')
        
        response, status_code = AuthService.register_user(
            name, email, phone, password, dob, age, gender, state, city, pincode, address, profile_image
        )
        return jsonify(response), status_code

    @staticmethod
    def login():
        data = request.json
        identifier = data.get('identifier')
        password = data.get('password')
        
        response, status_code = AuthService.login_user(identifier, password)
        return jsonify(response), status_code

    @staticmethod
    def get_user(current_user_id):
        response, status_code = AuthService.get_user(current_user_id)
        return jsonify(response), status_code

    @staticmethod
    def update_user(current_user_id):
        data = request.json
        name = data.get('name')
        phone = data.get('phone')
        city = data.get('city')
        address = data.get('address')
        
        response, status_code = AuthService.update_user(current_user_id, name, phone, city, address)
        return jsonify(response), status_code
