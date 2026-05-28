from db.connection import get_db_connection

class DonorModel:
    @staticmethod
    def create_donor(user_id, name, blood_group, location, contact):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO donors (user_id, name, blood_group, location, contact) 
                   VALUES (%s, %s, %s, %s, %s)""",
                (user_id, name, blood_group, location, contact)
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
    def get_donor_by_user_id(user_id):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM donors WHERE user_id = %s", (user_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def search_donors(blood_group, location):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor(dictionary=True)
        try:
            query = "SELECT name, blood_group, location, contact, is_available, last_donated_date FROM donors WHERE blood_group = %s AND location LIKE %s ORDER BY is_available DESC, name ASC"
            cursor.execute(query, (blood_group, f"%{location}%"))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update_donor(user_id, name, blood_group, location, contact):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor()
        try:
            cursor.execute(
                """UPDATE donors 
                   SET name=%s, blood_group=%s, location=%s, contact=%s 
                   WHERE user_id=%s""",
                (name, blood_group, location, contact, user_id)
            )
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update_availability(user_id, is_available):
        conn = get_db_connection()
        if not conn:
            raise Exception("Database connection failed")
            
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE donors SET is_available=%s WHERE user_id=%s",
                (is_available, user_id)
            )
            conn.commit()
            return cursor.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cursor.close()
            conn.close()
