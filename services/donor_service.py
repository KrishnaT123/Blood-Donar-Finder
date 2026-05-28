from models.donor_model import DonorModel

class DonorService:
    @staticmethod
    def register_donor(user_id, name, blood_group, location, contact):
        if not all([name, blood_group, location, contact]):
            return {"error": "All fields are required"}, 400
            
        existing_donor = DonorModel.get_donor_by_user_id(user_id)
        if existing_donor:
            return {"error": "User already has a registered donor profile"}, 400
            
        try:
            donor_id = DonorModel.create_donor(user_id, name, blood_group, location, contact)
            return {"message": "Donor profile created successfully", "donor_id": donor_id}, 201
        except Exception as e:
            if "Duplicate entry" in str(e) or "Duplicate" in str(e):
                return {"error": "Contact number is already registered"}, 400
            return {"error": str(e)}, 500

    @staticmethod
    def search_donors(blood_group, location):
        if not blood_group or not location:
            return {"error": "Blood group and location are required"}, 400
            
        try:
            donors = DonorModel.search_donors(blood_group, location)
            return {"donors": donors}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @staticmethod
    def update_donor(user_id, name, blood_group, location, contact):
        if not all([name, blood_group, location, contact]):
            return {"error": "All fields are required"}, 400
            
        try:
            updated_rows = DonorModel.update_donor(user_id, name, blood_group, location, contact)
            if updated_rows == 0:
                return {"error": "Donor profile not found for this user"}, 404
            return {"message": "Donor profile updated successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500

    @staticmethod
    def update_availability(user_id, is_available):
        if is_available is None:
            return {"error": "Availability status is required"}, 400
            
        try:
            updated_rows = DonorModel.update_availability(user_id, is_available)
            if updated_rows == 0:
                return {"error": "Donor profile not found for this user"}, 404
            return {"message": "Availability updated successfully"}, 200
        except Exception as e:
            return {"error": str(e)}, 500
