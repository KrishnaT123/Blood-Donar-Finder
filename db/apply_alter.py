import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config
import mysql.connector

try:
    conn = mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME
    )
    cur = conn.cursor()

    try:
        cur.execute("ALTER TABLE users ADD COLUMN profile_image LONGTEXT;")
        print("Added profile_image to users")
    except Exception as e:
        print(f"users table error: {e}")

    try:
        cur.execute("ALTER TABLE donors ADD COLUMN is_available BOOLEAN DEFAULT TRUE;")
        print("Added is_available to donors")
    except Exception as e:
        print(f"donors table error: {e}")

    try:
        cur.execute("ALTER TABLE donors ADD COLUMN last_donated_date DATE;")
        print("Added last_donated_date to donors")
    except Exception as e:
        print(f"donors table error: {e}")

    conn.commit()
    print("Alter statements complete.")

except mysql.connector.Error as err:
    print(f"Database Error: {err}")
finally:
    if 'conn' in locals() and conn.is_connected():
        cur.close()
        conn.close()
