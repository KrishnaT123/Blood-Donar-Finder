import random
from datetime import datetime, timedelta
from utils.helpers import hash_password
from db.connection import get_db_connection

first_names = ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Anjali", "Rohan", "Neha", "Karan", "Pooja", "Arjun", "Kavita", "Suresh", "Divya", "Deepak", "Riya", "Manoj", "Shreya", "Ravi", "Aarti"]
last_names = ["Kumar", "Singh", "Sharma", "Patel", "Verma", "Gupta", "Yadav", "Reddy", "Joshi", "Das"]
cities = ["Indore", "Bhopal", "Mumbai", "Delhi", "Pune", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Ahmedabad", "Jaipur", "Lucknow"]
blood_groups = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

def generate_random_phone():
    return f"9{''.join([str(random.randint(0, 9)) for _ in range(9)])}"

def seed_database():
    conn = get_db_connection()
    if not conn:
        print("Failed to connect to database")
        return
        
    cursor = conn.cursor()
    print("Starting database seeding...")
    
    hashed_pw = hash_password("password123")
    today = datetime.now()
    
    for i in range(40):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        email = f"{name.replace(' ', '.').lower()}{random.randint(1, 999)}@example.com"
        phone = generate_random_phone()
        city = random.choice(cities)
        state = "State"
        pincode = f"4{''.join([str(random.randint(0, 9)) for _ in range(5)])}"
        address = f"Flat {random.randint(1, 100)}, Sample Society, {city}"
        
        dob = today - timedelta(days=random.randint(18*365, 50*365))
        age = (today - dob).days // 365
        gender = random.choice(["Male", "Female"])
        
        try:
            # Insert User
            cursor.execute(
                """INSERT INTO users (name, email, phone, password_hash, dob, age, gender, state, city, pincode, address) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (name, email, phone, hashed_pw, dob.strftime('%Y-%m-%d'), age, gender, state, city, pincode, address)
            )
            user_id = cursor.lastrowid
            
            # Insert Donor
            bg = random.choice(blood_groups)
            is_available = random.choice([True, False, True, True]) # 75% available
            
            cursor.execute(
                """INSERT INTO donors (user_id, name, blood_group, location, contact, is_available) 
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (user_id, name, bg, city, phone, is_available)
            )
        except Exception as e:
            print(f"Error inserting row: {e}")
            continue
            
    conn.commit()
    cursor.close()
    conn.close()
    print("Successfully seeded 40 user and donor profiles!")

if __name__ == "__main__":
    seed_database()
