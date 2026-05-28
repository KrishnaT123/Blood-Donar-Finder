from db.connection import get_db_connection

class UserModel:
    @staticmethod
    def create_user(name, email, phone, hashed_pw, dob, age, gender, state, city, pincode, address, profile_image=None):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO users (name, email, phone, password_hash, dob, age, gender, state, city, pincode, address, profile_image) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (name, email, phone, hashed_pw, dob, age, gender, state, city, pincode, address, profile_image)
            )
            conn.commit()
            return cursor.lastrowid
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_user_by_identifier(identifier):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE email = %s OR phone = %s", (identifier, identifier))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_user_by_id(user_id):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update_user(user_id, name, phone, city, address):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE users SET name=%s, phone=%s, city=%s, address=%s WHERE id=%s",
                (name, phone, city, address, user_id)
            )
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()
