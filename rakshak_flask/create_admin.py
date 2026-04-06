from db import query
import bcrypt
from config import Config

def create_admin():
    print("🛡️ Creating system administrator...")
    try:
        email = Config.ADMIN_EMAIL or "admin@rakshak.in"
        password = Config.ADMIN_PASSWORD or "admin123"
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        
        # Check if exists
        admin_exists = query("SELECT id FROM donors WHERE email = %s", (email,))
        
        if admin_exists:
            print(f"Update: Admin {email} already exists. Updating password...")
            query("UPDATE donors SET password = %s, role = 'admin', is_verified = 1 WHERE email = %s", (hashed, email), fetch=False)
        else:
            query("""
                INSERT INTO donors (full_name, email, phone, password, blood_group, city, state, is_verified, role, availability)
                VALUES (%s, %s, %s, %s, %s, %s, %s, 1, 'admin', 'available')
            """, ("System Administrator", email, "0000000000", hashed, "O+", "AdminCity", "AdminState"), fetch=False)
        
        print(f"✅ Admin account ready!")
        print(f"📧 Admin Email: {email}")
        print(f"🔑 Password: {password}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    create_admin()
