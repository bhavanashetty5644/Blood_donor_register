import mysql.connector
from config import Config

def clear_donors():
    print("🧹 Cleaning up donor registry...")
    try:
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = conn.cursor()
        
        # Delete all except the one with role 'admin'
        cursor.execute("DELETE FROM donors WHERE role != 'admin'")
        conn.commit()
        
        # Reset requests too for a clean test
        cursor.execute("DELETE FROM blood_requests")
        conn.commit()
        
        cursor.close()
        conn.close()
        print("✅ Registry cleared! Only the admin account remains.")
        print("🚀 You can now start fresh registration tests.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    clear_donors()
