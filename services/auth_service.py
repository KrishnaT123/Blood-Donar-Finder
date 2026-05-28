from models.user_model import UserModel
from models.donor_model import DonorModel
from utils.helpers import hash_password, check_password, generate_token

class AuthService:
    @staticmethod
    def register_user(name, email, phone, password, dob, age, gender, state, city, pincode, address, profile_image=None):
        if not all([name, email, phone, password]):
            return {"error": "Name, email, phone, and password are required"}, 400
        
        # Check if email or phone already exists
        existing_email = UserModel.get_user_by_identifier(email)
        if existing_email:
            return {"error": "Email is already registered"}, 400
            
        existing_phone = UserModel.get_user_by_identifier(phone)
        if existing_phone:
            return {"error": "Phone number is already registered"}, 400
            
        hashed_pw = hash_password(password)
        try:
            user_id = UserModel.create_user(
                name, email, phone, hashed_pw, dob, age, gender, state, city, pincode, address, profile_image
            )
            return {"message": "User registered successfully", "user_id": user_id}, 201
        except Exception as e:
            return {"error": str(e)}, 500

    @staticmethod
    def login_user(identifier, password):
        if not identifier or not password:
            return {"error": "Email/Phone and password are required"}, 400
            
        user = UserModel.get_user_by_identifier(identifier)
        if not user:
            return {"error": "Invalid credentials"}, 401
            
        if not check_password(password, user['password_hash']):
            return {"error": "Invalid credentials"}, 401
            
        token = generate_token(user['id'])
        
        donor_info = DonorModel.get_donor_by_user_id(user['id'])
        
        user_data = {
            "id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "phone": user['phone'],
            "profile_image": user.get('profile_image'),
            "is_donor": bool(donor_info),
            "blood_group": donor_info['blood_group'] if donor_info else None,
            "is_available": bool(donor_info.get('is_available')) if donor_info else False
        }
        
        return {"message": "Login successful", "token": token, "user": user_data}, 200

    @staticmethod
    def get_user(user_id):
        user = UserModel.get_user_by_id(user_id)
        if not user:
            return {"error": "User not found"}, 404
            
        donor_info = DonorModel.get_donor_by_user_id(user_id)
        
        user_data = {
            "id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "phone": user['phone'],
            "profile_image": user.get('profile_image'),
            "city": user.get('city'),
            "address": user.get('address'),
            "is_donor": bool(donor_info),
            "blood_group": donor_info['blood_group'] if donor_info else None,
            "is_available": bool(donor_info.get('is_available')) if donor_info else False
        }
        
        return user_data, 200

    @staticmethod
    def update_user(user_id, name, phone, city, address):
        if not all([name, phone, city, address]):
            return {"error": "All fields (name, phone, city, address) are required"}, 400
            
        try:
            updated_rows = UserModel.update_user(user_id, name, phone, city, address)
            if updated_rows == 0:
                # Might happen if data is unchanged, or user not found. Let's just return success anyway if no exception.
                pass
            return {"message": "Profile updated successfully"}, 200
        except Exception as e:
            if "Duplicate entry" in str(e) or "Duplicate" in str(e):
                return {"error": "Phone number is already associated with another account"}, 400
            return {"error": str(e)}, 500
