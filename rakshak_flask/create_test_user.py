import mysql.connector
import bcrypt
from config import Config

def create_test_user():
    print("🛠️ Creating test user...")
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = conn.cursor()
        
        email = "test@example.com"
        password = "password123"
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        
        cursor.execute("DELETE FROM donors WHERE email = %s", (email,))
        
        cursor.execute("""
            INSERT INTO donors (full_name, email, phone, password, blood_group, city, state, is_verified, role, availability)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 1, 'donor', 'available')
        """, ("Test User", email, "1234567890", hashed, "O+", "City", "State"))
        
        conn.commit()
        cursor.close()
        conn.close()
        print(f"✅ Test user created!")
        print(f"📧 Email: {email}")
        print(f"🔑 Password: {password}")
        print("🚀 You can now login with these credentials.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    create_test_user()
