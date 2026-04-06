import mysql.connector
from config import Config
import json

def diagnostic():
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM donors")
        rows = cursor.fetchall()
        print("--- Donors Table Content ---")
        for row in rows:
            # Mask password
            row['password'] = '********'
            # Convert datetime to string for JSON
            if row.get('created_at'):
                row['created_at'] = str(row['created_at'])
            print(json.dumps(row, indent=2))
        
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    diagnostic()
