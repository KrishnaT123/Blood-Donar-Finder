import csv
import os
import sys
import bcrypt

# Add backend directory to Python path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config
import mysql.connector

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "donors_dataset.csv")

try:
    conn = mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME
    )
    cur = conn.cursor()

    # Create a system user to own the legacy data
    system_email = "system@bloodfinder.com"
    cur.execute("SELECT id FROM users WHERE email = %s", (system_email,))
    user = cur.fetchone()

    if not user:
        hashed_pw = bcrypt.hashpw("SystemPass123!".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        cur.execute("INSERT INTO users (email, password_hash) VALUES (%s, %s)", (system_email, hashed_pw))
        conn.commit()
        system_user_id = cur.lastrowid
    else:
        system_user_id = user[0]

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                cur.execute(
                    "INSERT INTO donors (user_id, name, blood_group, contact, location) VALUES (%s, %s, %s, %s, %s)",
                    (system_user_id, row["name"], row["blood_group"], row["contact"], row["location"])
                )
            except mysql.connector.Error as e:
                # Ignore duplicates
                if "Duplicate entry" not in str(e):
                    print(f"Error inserting {row['name']}: {e}")

    conn.commit()
    print("Dataset loaded successfully into MySQL!")

except mysql.connector.Error as err:
    print(f"Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cur.close()
        conn.close()
