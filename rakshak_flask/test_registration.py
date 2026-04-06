import mysql.connector
import bcrypt
from config import Config

def register_test_donor():
    print("🛠️ Manually registering a test donor...")
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = conn.cursor()
        
        email = "manual_test@example.com"
        password = "password123"
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        
        cursor.execute("DELETE FROM donors WHERE email = %s", (email,))
        
        cursor.execute("""
            INSERT INTO donors (full_name, email, phone, password, blood_group, city, state, is_verified, role, availability)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 0, 'donor', 'available')
        """, ("Manual Test Donor", email, "0987654321", hashed, "AB+", "TestCity", "TestState"))
        
        conn.commit()
        cursor.close()
        conn.close()
        print(f"✅ Manual test donor registered successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    register_test_donor()
